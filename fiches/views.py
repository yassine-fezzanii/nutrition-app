from decimal import Decimal, InvalidOperation

from django.shortcuts import render, get_object_or_404
from django.db.models import Q
from django.db import ProgrammingError
from django.http import JsonResponse

from .models import FicheTechnique, RegimeNutrition
from .services import get_detail_fiche_context, get_nutrition_fiche_sql


DEFAULT_NOMBRE_PERSONNE = Decimal('10')


def _to_decimal(value, default=Decimal('0')):
    if value is None:
        return default
    try:
        return Decimal(value)
    except (InvalidOperation, TypeError, ValueError):
        return default


def _read_total_field(totaux, object_key, dict_key):
    if totaux is None:
        return Decimal('0')
    if hasattr(totaux, object_key):
        return _to_decimal(getattr(totaux, object_key))
    if isinstance(totaux, dict):
        return _to_decimal(totaux.get(dict_key))
    return Decimal('0')


def liste_fiches(request):
    """Page d'accueil : liste + filtre (équivalent de l'écran 'GESTION DES FICHES TECHNIQUES')."""
    q = request.GET.get('q', '').strip()
    etat = request.GET.get('etat', 'tous')  # actif / non_actif / tous

    fiches = FicheTechnique.objects.all().order_by('code')

    if q:
        fiches = fiches.filter(Q(code__icontains=q) | Q(designation__icontains=q))

    if etat == 'actif':
        fiches = fiches.filter(actif=True)
    elif etat == 'non_actif':
        fiches = fiches.filter(actif=False)

    return render(request, 'fiches/liste_fiches.html', {
        'fiches': fiches,
        'q': q,
        'etat': etat,
    })


def detail_fiche(request, code):
    """Détail d'une fiche + panneau nutritionnel calculé automatiquement."""
    contexte = get_detail_fiche_context(code)
    fiche = get_object_or_404(FicheTechnique, code=code)

    if contexte is None:
        contexte = {
            'fiche': fiche,
            'lignes_detail': [],
            'lignes_nutrition': [],
            'totaux': None,
            'total_prix_lignes': 0,
            'nutrition_mode': 'missing',
        }

    contexte['nutrition_error'] = None
    if contexte.get('nutrition_mode') == 'fallback' and not contexte.get('totaux'):
        contexte['nutrition_error'] = (
            "Le schéma nutritionnel n'est pas présent dans la base de données. "
            "Exécutez sql/nutrition_schema.sql sur GClinique_MarocOLIV."
        )

    nombre_personne_raw = request.GET.get('nombre_personne', '').strip()
    nombre_personne = DEFAULT_NOMBRE_PERSONNE
    nombre_personne_error = None

    if nombre_personne_raw:
        try:
            nombre_personne = Decimal(nombre_personne_raw)
        except InvalidOperation:
            nombre_personne_error = "Le nombre de personne doit être un entier valide."
            nombre_personne = DEFAULT_NOMBRE_PERSONNE

    if nombre_personne < 1:
        nombre_personne_error = "Le nombre de personne doit être supérieur ou égal à 1."
        nombre_personne = DEFAULT_NOMBRE_PERSONNE

    nombre_personne = nombre_personne.quantize(Decimal('1'))
    base_personnes = _to_decimal(fiche.nombre_personne, DEFAULT_NOMBRE_PERSONNE)
    if base_personnes <= 0:
        base_personnes = DEFAULT_NOMBRE_PERSONNE
    ratio = nombre_personne / base_personnes

    nutrition_index = {}
    for nutrition_ligne in contexte.get('lignes_nutrition', []):
        if hasattr(nutrition_ligne, 'code_regime'):
            regime_key = str(getattr(nutrition_ligne, 'code_regime', '') or '').strip()
            codart_key = str(getattr(nutrition_ligne, 'codart', '') or '').strip()
            calories_value = _to_decimal(getattr(nutrition_ligne, 'calories', None))
            proteines_value = _to_decimal(getattr(nutrition_ligne, 'proteines', None))
            glucides_value = _to_decimal(getattr(nutrition_ligne, 'glucides', None))
            lipides_value = _to_decimal(getattr(nutrition_ligne, 'lipides', None))
            fibres_value = _to_decimal(getattr(nutrition_ligne, 'fibres', None))
        else:
            regime_key = str(nutrition_ligne.get('code_regime') or nutrition_ligne.get('Code_regime') or '').strip()
            codart_key = str(nutrition_ligne.get('codart') or nutrition_ligne.get('Codart') or '').strip()
            calories_value = _to_decimal(nutrition_ligne.get('calories') or nutrition_ligne.get('Calories'))
            proteines_value = _to_decimal(nutrition_ligne.get('proteines') or nutrition_ligne.get('Proteines'))
            glucides_value = _to_decimal(nutrition_ligne.get('glucides') or nutrition_ligne.get('Glucides'))
            lipides_value = _to_decimal(nutrition_ligne.get('lipides') or nutrition_ligne.get('Lipides'))
            fibres_value = _to_decimal(nutrition_ligne.get('fibres') or nutrition_ligne.get('Fibres'))

        if regime_key and codart_key:
            nutrition_index[(regime_key, codart_key)] = {
                'calories': calories_value * ratio,
                'proteines': proteines_value * ratio,
                'glucides': glucides_value * ratio,
                'lipides': lipides_value * ratio,
                'fibres': fibres_value * ratio,
            }

    lignes_detail_affiche = []
    for ligne in contexte.get('lignes_detail', []):
        if contexte.get('legacy_mode'):
            article = ligne.get('Designation_Article') or ligne.get('Codart')
            regime = ligne.get('Code_regime')
            codart = ligne.get('Codart')
            unite = ligne.get('Unite_Grammage')
            quantite_source = _to_decimal(ligne.get('Quantite'))
            prix_source = _to_decimal(ligne.get('prix'))
        else:
            codart = getattr(ligne, 'codart', None)
            codart = getattr(codart, 'code', '')
            article = getattr(getattr(ligne, 'codart', None), 'designation', None) or codart
            regime = getattr(ligne, 'code_regime', '')
            unite = getattr(ligne, 'unite_grammage', '')
            quantite_source = _to_decimal(getattr(ligne, 'quantite', None))
            prix_source = _to_decimal(getattr(ligne, 'prix', None))

        nutrition_values = nutrition_index.get((str(regime).strip(), str(codart).strip()), None)
        if nutrition_values is None:
            nutrition_values = {
                'calories': Decimal('0'),
                'proteines': Decimal('0'),
                'glucides': Decimal('0'),
                'lipides': Decimal('0'),
                'fibres': Decimal('0'),
            }

        lignes_detail_affiche.append({
            'article': article,
            'regime': regime,
            'codart': codart,
            'unite': unite,
            'quantite': quantite_source * ratio,
            'prix': prix_source * ratio,
            'calories': nutrition_values['calories'],
            'proteines': nutrition_values['proteines'],
            'glucides': nutrition_values['glucides'],
            'lipides': nutrition_values['lipides'],
            'fibres': nutrition_values['fibres'],
        })

    total_prix_lignes = sum((ligne['prix'] for ligne in lignes_detail_affiche), Decimal('0'))
    cout_total_fiche = _to_decimal(fiche.cout_total_fiche) * ratio

    regimes = []
    regimes_seen = set()
    regime_codes = []
    for ligne in lignes_detail_affiche:
        regime_code = str(ligne.get('regime') or '').strip()
        if not regime_code or regime_code in regimes_seen:
            continue
        regimes_seen.add(regime_code)
        regime_codes.append(regime_code)

    # Include all active regimes (even those not present in this fiche's ingredients)
    try:
        regimes_db = RegimeNutrition.objects.filter(actif=True).order_by('code_regime')
        for regime in regimes_db:
            if regime.code_regime in regimes_seen:
                continue
            regimes_seen.add(regime.code_regime)
            regime_codes.append(regime.code_regime)
    except ProgrammingError:
        pass

    try:
        regimes_db = RegimeNutrition.objects.filter(code_regime__in=regime_codes, actif=True).order_by('code_regime')
        for regime in regimes_db:
            regimes.append({
                'code': regime.code_regime,
                'designation': regime.designation,
                'max_calories_recette': regime.max_calories_recette,
                'max_calories_personne': regime.max_calories_personne,
                'max_proteines': regime.max_proteines,
                'max_glucides': regime.max_glucides,
                'max_lipides': regime.max_lipides,
                'max_fibres': regime.max_fibres,
            })
    except ProgrammingError:
        regimes = []

    loaded_codes = {regime['code'] for regime in regimes}
    for regime_code in regime_codes:
        if regime_code in loaded_codes:
            continue
        regimes.append({
            'code': regime_code,
            'designation': f"Régime {regime_code}",
            'max_calories_recette': None,
            'max_calories_personne': None,
            'max_proteines': None,
            'max_glucides': None,
            'max_lipides': None,
            'max_fibres': None,
        })

    totaux = contexte.get('totaux')
    totaux_affiches = None
    if totaux:
        calories_total = _read_total_field(totaux, 'calories_total', 'calories') * ratio
        proteines_total = _read_total_field(totaux, 'proteines_total', 'proteines') * ratio
        lipides_total = _read_total_field(totaux, 'lipides_total', 'lipides') * ratio
        glucides_total = _read_total_field(totaux, 'glucides_total', 'glucides') * ratio
        fibres_total = _read_total_field(totaux, 'fibres_total', 'fibres') * ratio
        calories_personne = calories_total / nombre_personne if nombre_personne else Decimal('0')
        proteines_personne = proteines_total / nombre_personne if nombre_personne else Decimal('0')
        lipides_personne = lipides_total / nombre_personne if nombre_personne else Decimal('0')
        glucides_personne = glucides_total / nombre_personne if nombre_personne else Decimal('0')
        fibres_personne = fibres_total / nombre_personne if nombre_personne else Decimal('0')

        if hasattr(totaux, 'tous_ingredients_mappes'):
            tous_ingredients_mappes = bool(totaux.tous_ingredients_mappes)
        elif isinstance(totaux, dict):
            tous_ingredients_mappes = bool(totaux.get('tous_ingredients_mappes', True))
        else:
            tous_ingredients_mappes = True

        totaux_affiches = {
            'calories_total': calories_total,
            'calories_personne': calories_personne,
            'proteines_total': proteines_total,
            'proteines_personne': proteines_personne,
            'lipides_total': lipides_total,
            'lipides_personne': lipides_personne,
            'glucides_total': glucides_total,
            'glucides_personne': glucides_personne,
            'fibres_total': fibres_total,
            'fibres_personne': fibres_personne,
            'tous_ingredients_mappes': tous_ingredients_mappes,
        }

    contexte.update({
        'nombre_personne_saisie': nombre_personne,
        'nombre_personne_error': nombre_personne_error,
        'lignes_detail_affiche': lignes_detail_affiche,
        'total_prix_lignes_affiche': total_prix_lignes,
        'cout_total_fiche_affiche': cout_total_fiche,
        'totaux_affiches': totaux_affiches,
        'regimes': regimes,
    })

    return render(request, 'fiches/detail_fiche.html', contexte)


def api_nutrition_fiche(request, code):
    """Endpoint JSON, réutilisable par le prototype HTML / futur appel AJAX."""
    totaux, lignes = get_nutrition_fiche_sql(code)

    if not totaux:
        return JsonResponse({'error': 'Fiche introuvable ou sans ingrédient mappé'}, status=404)

    return JsonResponse({
        'code_fiche': totaux.code_fiche,
        'designation': totaux.designation,
        'nombre_personne': float(totaux.nombre_personne),
        'totaux': {
            'calories': float(totaux.calories_total),
            'proteines': float(totaux.proteines_total),
            'lipides': float(totaux.lipides_total),
            'glucides': float(totaux.glucides_total),
            'fibres': float(totaux.fibres_total),
            'sodium': float(totaux.sodium_total),
        },
        'par_personne': {
            'calories': float(totaux.calories_personne),
            'proteines': float(totaux.proteines_personne),
            'lipides': float(totaux.lipides_personne),
            'glucides': float(totaux.glucides_personne),
            'fibres': float(totaux.fibres_personne),
            'sodium': float(totaux.sodium_personne),
        },
        'tous_ingredients_mappes': bool(totaux.tous_ingredients_mappes),
    })
