"""
Script de diagnostic pour comprendre pourquoi les valeurs nutritionnelles sont à 0.
Lance avec : python diagnostic_nutrition.py
"""
import os
import sys

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
import django
django.setup()

from django.db import connection

CODE_FICHE = "FT000001"  # <-- la fiche que tu as ouverte

print("=" * 70)
print("DIAGNOSTIC NUTRITIONNEL")
print("=" * 70)

def requete(sql, params=None):
    with connection.cursor() as cursor:
        cursor.execute(sql, params or [])
        columns = [col[0] for col in cursor.description]
        return [dict(zip(columns, row)) for row in cursor.fetchall()]

# 1. Vérifier que la fiche existe
print(f"\n[1] Fiche {CODE_FICHE}")
fiches = requete("SELECT Code, Designation, Nombre_Personne FROM dbo.Fiche_technique WHERE Code = %s", [CODE_FICHE])
if not fiches:
    print("   ERREUR : fiche introuvable !")
    sys.exit(1)
f = fiches[0]
print(f"   Trouvée : {f['Designation']} - {f['Nombre_Personne']} personne(s)")

# 2. Ingrédients de la fiche
print(f"\n[2] Ingrédients de la fiche {CODE_FICHE}")
ingredients = requete("""
    SELECT d.Code_Fiche, d.Code_regime, d.Codart, a.Designation AS Designation_Article,
           d.Unite_Grammage, d.Quantite
    FROM dbo.Detaille_Fiche_Technique d
    LEFT JOIN dbo.Nature_article_Cuisine a ON a.Code = d.Codart
    WHERE d.Code_Fiche = %s
    ORDER BY d.Code_regime, d.Codart
""", [CODE_FICHE])
print(f"   {len(ingredients)} ligne(s) trouvée(s)")
for ing in ingredients[:10]:
    print(f"   - {ing['Codart']} | {ing['Designation_Article']} | {ing['Quantite']} {ing['Unite_Grammage']}")
if len(ingredients) > 10:
    print(f"   ... et {len(ingredients) - 10} autre(s)")

# 3. Table de composition nutritionnelle (CIQUAL)
print(f"\n[3] Table_Composition_Nutritionnelle")
nb_nutriments = requete("SELECT COUNT(*) AS nb FROM dbo.Table_Composition_Nutritionnelle")[0]["nb"]
print(f"   {nb_nutriments} aliment(s) référencé(s)")
if nb_nutriments == 0:
    print("   VIDE : aucune valeur nutritionnelle importée !")

# 4. Mapping Article -> Nutrition
print(f"\n[4] Article_Nutrition (mapping article -> nutriment)")
nb_mapping = requete("SELECT COUNT(*) AS nb FROM dbo.Article_Nutrition")[0]["nb"]
print(f"   {nb_mapping} correspondance(s)")
if nb_mapping == 0:
    print("   VIDE : aucun article n'est lié à un nutriment !")

# 5. Quels ingrédients de la fiche sont mappés ?
print(f"\n[5] Vérification du mapping pour les ingrédients de {CODE_FICHE}")
codarts = [ing["Codart"] for ing in ingredients]
if codarts:
    placeholders = ",".join(["%s"] * len(codarts))
    mapping = requete(f"""
        SELECT an.Codart, an.Code_Nutriment, tc.Libelle
        FROM dbo.Article_Nutrition an
        JOIN dbo.Table_Composition_Nutritionnelle tc ON tc.Code_Nutriment = an.Code_Nutriment
        WHERE an.Codart IN ({placeholders})
    """, codarts)
    codes_mappes = {m["Codart"] for m in mapping}
    print(f"   {len(mapping)} ingrédient(s) mappé(s) sur {len(codarts)} total")
    for m in mapping:
        print(f"   OK : {m['Codart']} -> {m['Code_Nutriment']} ({m['Libelle']})")
    non_mappes = [c for c in codarts if c not in codes_mappes]
    if non_mappes:
        print(f"   NON MAPPÉS ({len(non_mappes)}) : {', '.join(non_mappes)}")

# 6. Que renvoie la vue SQL ?
print(f"\n[6] Vue vw_Nutrition_Ingredient pour {CODE_FICHE}")
vue = requete("""
    SELECT Codart, Quantite_Grammes, Calories, Proteines, Glucides, Lipides, Fibres, Est_Mappe
    FROM dbo.vw_Nutrition_Ingredient
    WHERE Code_Fiche = %s
""", [CODE_FICHE])
if not vue:
    print("   Aucune ligne dans la vue (vérifie que le script SQL a été exécuté)")
else:
    for v in vue:
        print(f"   {v['Codart']} | {v['Quantite_Grammes']}g | Est_Mappe={v['Est_Mappe']} | "
              f"Cal={v['Calories']} Pro={v['Proteines']} Glu={v['Glucides']} Lip={v['Lipides']} Fib={v['Fibres']}")

# 7. Totaux fiche
print(f"\n[7] Vue vw_Nutrition_Fiche pour {CODE_FICHE}")
totaux = requete("SELECT * FROM dbo.vw_Nutrition_Fiche WHERE Code_Fiche = %s", [CODE_FICHE])
if not totaux:
    print("   Aucun total (la vue est vide ou la fiche n'a pas d'ingrédient mappé)")
else:
    t = totaux[0]
    print(f"   Calories total : {t['Calories_Total']}")
    print(f"   Protéines total : {t['Proteines_Total']}")
    print(f"   Tous mappés : {t['Tous_Ingredients_Mappes']}")

print("\n" + "=" * 70)
print("DIAGNOSTIC TERMINÉ")
print("=" * 70)
