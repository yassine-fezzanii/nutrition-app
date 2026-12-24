"""
Logique métier du calcul nutritionnel.

Deux façons d'obtenir le résultat, au choix :
1) via les vues SQL Server (vw_Nutrition_Fiche / vw_Nutrition_Ingredient)
   -> le plus performant, calcul fait côté base (voir get_nutrition_fiche_sql)
2) via le calcul en Python à partir des tables brutes
   -> utile en debug, ou si on veut appliquer une logique supplémentaire
      (ex: alerter sur les ingrédients non mappés) sans dépendre des vues.
"""
from decimal import Decimal

from django.db import ProgrammingError, connection

from .models import (
    DetailleFicheTechnique,
    ArticleNutrition,
    FicheTechnique,
    NutritionFiche,
    NutritionIngredient,
)

# Facteurs de conversion vers grammes (poids par défaut pour une unité 'UN')
UNITE_VERS_GRAMMES = {
    'KG': Decimal('1000'),
    'GR': Decimal('1'),
    'LT': Decimal('1000'),   # approximation densité eau
    'CL': Decimal('10'),
    'UN': Decimal('100'),    # poids moyen par défaut, à affiner par article si besoin
}


def quantite_en_grammes(quantite: Decimal, unite: str) -> Decimal:
    facteur = UNITE_VERS_GRAMMES.get((unite or '').upper(), Decimal('1'))
    return quantite * facteur


def fetch_detail_lines_legacy(code_fiche: str):
    """Lit Detaille_Fiche_Technique sans dépendre d'une colonne Id technique."""
    with connection.cursor() as cursor:
        cursor.execute(
            """
            SELECT
                d.Code_Fiche,
                d.Code_regime,
                d.Codart,
                a.Designation AS Designation_Article,
                d.Unite_Grammage,
                d.Quantite,
                d.prix
            FROM dbo.Detaille_Fiche_Technique d
            LEFT JOIN dbo.Nature_article_Cuisine a ON a.Code = d.Codart
            WHERE d.Code_Fiche = %s
            ORDER BY d.Code_regime, d.Codart
            """,
            [code_fiche],
        )
        columns = [column[0] for column in cursor.description]
        return [dict(zip(columns, row)) for row in cursor.fetchall()]


def get_nutrition_fiche_sql(code_fiche: str):
    """
    Version RECOMMANDÉE : lit directement les vues SQL Server
    (calcul fait côté base -> rapide même sur de grosses fiches).
    Retourne (totaux, lignes_ingredients) ou (None, []) si fiche introuvable.
    """
    try:
        totaux = NutritionFiche.objects.filter(code_fiche=code_fiche).first()
        lignes = list(NutritionIngredient.objects.filter(code_fiche=code_fiche))
        return totaux, lignes
    except ProgrammingError:
        try:
            fallback = get_nutrition_fiche_python(code_fiche)
        except ProgrammingError:
            return None, []

        if not fallback:
            return None, []
        return fallback['totaux'], fallback['detail']


def get_nutrition_fiche_python(code_fiche: str):
    """
    Version alternative : calcul entièrement en Python à partir des
    tables brutes (Detaille_Fiche_Technique + Article_Nutrition).
    Pratique si les vues SQL ne sont pas encore déployées.
    """
    fiche = FicheTechnique.objects.filter(code=code_fiche).first()
    if not fiche:
        return None

    lignes = list(
        DetailleFicheTechnique.objects.filter(code_fiche_id=code_fiche)
        .values('code_fiche_id', 'code_regime', 'codart_id', 'unite_grammage', 'quantite')
    )

    # Pré-charge le mapping article -> nutriment en un seul aller-retour DB
    codarts = [l['codart_id'] for l in lignes]
    try:
        mapping = {
            am.codart: am.code_nutriment
            for am in ArticleNutrition.objects.filter(codart__in=codarts).select_related('code_nutriment')
        }
    except ProgrammingError:
        return None

    totaux = {
        'calories': Decimal('0'), 'proteines': Decimal('0'), 'lipides': Decimal('0'),
        'glucides': Decimal('0'), 'fibres': Decimal('0'), 'sodium': Decimal('0'),
    }
    detail = []
    ingredients_non_mappes = []

    for ligne in lignes:
        nutriment = mapping.get(ligne['codart_id'])
        grammes = quantite_en_grammes(ligne['quantite'], ligne['unite_grammage'])

        if nutriment is None:
            ingredients_non_mappes.append(ligne['codart_id'])
            valeurs = {'calories': 0, 'proteines': 0, 'lipides': 0, 'glucides': 0, 'fibres': 0, 'sodium': 0}
        else:
            valeurs = {
                'calories': grammes * nutriment.calories_100g / 100,
                'proteines': grammes * nutriment.proteines_100g / 100,
                'lipides': grammes * nutriment.lipides_100g / 100,
                'glucides': grammes * nutriment.glucides_100g / 100,
                'fibres': grammes * nutriment.fibres_100g / 100,
                'sodium': grammes * nutriment.sodium_100g / 100,
            }
            for k in totaux:
                totaux[k] += valeurs[k]

        detail.append({
            'codart': ligne['codart_id'],
            'quantite': ligne['quantite'],
            'unite': ligne['unite_grammage'],
            'grammes': grammes,
            **valeurs,
        })

    nb_personnes = fiche.nombre_personne or Decimal('1')
    par_personne = {k: (v / nb_personnes if nb_personnes else 0) for k, v in totaux.items()}

    return {
        'fiche': fiche,
        'totaux': totaux,
        'par_personne': par_personne,
        'detail': detail,
        'ingredients_non_mappes': ingredients_non_mappes,
    }


def get_detail_fiche_context(code_fiche: str):
    """Construit le contexte complet pour la page détail fiche.

    Essaie d'abord les vues SQL nutritionnelles. Si elles ne sont pas
    disponibles, renvoie au moins les lignes de détail et le coût calculé
    depuis la table Detaille_Fiche_Technique.
    """
    fiche = FicheTechnique.objects.filter(code=code_fiche).first()
    if not fiche:
        return None

    try:
        lignes_detail = list(
            DetailleFicheTechnique.objects.select_related('code_fiche', 'codart')
            .filter(code_fiche_id=code_fiche)
            .order_by('code_regime', 'codart__designation')
        )
        legacy_mode = False
    except ProgrammingError:
        lignes_detail = fetch_detail_lines_legacy(code_fiche)
        legacy_mode = True

    total_prix_lignes = Decimal('0')
    for ligne in lignes_detail:
        prix = ligne.prix if not legacy_mode else ligne.get('prix')
        if prix is not None:
            total_prix_lignes += prix

    totaux = None
    lignes_nutrition = []
    nutrition_mode = 'sql'

    try:
        totaux, lignes_nutrition = get_nutrition_fiche_sql(code_fiche)
    except Exception:
        nutrition_mode = 'fallback'
        fallback = get_nutrition_fiche_python(code_fiche)
        if fallback:
            totaux = fallback['totaux']
            lignes_nutrition = fallback['detail']
        else:
            totaux = None
            lignes_nutrition = []

    return {
        'fiche': fiche,
        'lignes_detail': lignes_detail,
        'lignes_nutrition': lignes_nutrition,
        'totaux': totaux,
        'total_prix_lignes': total_prix_lignes,
        'nutrition_mode': nutrition_mode,
        'legacy_mode': legacy_mode,
    }
