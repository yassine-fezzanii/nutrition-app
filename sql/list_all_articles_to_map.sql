/* ============================================================
   LISTE COMPLÈTE : Tous les articles utilisés dans TOUTES les fiches techniques
   qui ont besoin d'un mapping nutritionnel
   ============================================================ */

USE [GClinique_MarocOLIV]
GO

/* ------------------------------------------------------------
   1. Tous les Codart distincts dans Detaille_Fiche_Technique
   avec leur mapping actuel et le nombre de fiches qui les utilisent
   ------------------------------------------------------------ */
SELECT
    d.Codart,
    a.Designation,
    COUNT(DISTINCT d.Code_Fiche) AS Nb_Fiches_Utilisees,
    an.Code_Nutriment AS Mapping_Actuel,
    tc.Libelle AS Aliment_Actuel,
    tc.Calories_100g, tc.Proteines_100g, tc.Lipides_100g, tc.Glucides_100g, tc.Fibres_100g
FROM dbo.Detaille_Fiche_Technique d
LEFT JOIN dbo.Nature_article_Cuisine a ON a.Code = d.Codart
LEFT JOIN dbo.Article_Nutrition an ON an.Codart = d.Codart
LEFT JOIN dbo.Table_Composition_Nutritionnelle tc ON tc.Code_Nutriment = an.Code_Nutriment
GROUP BY d.Codart, a.Designation, an.Code_Nutriment, tc.Libelle, tc.Calories_100g, tc.Proteines_100g, tc.Lipides_100g, tc.Glucides_100g, tc.Fibres_100g
ORDER BY Nb_Fiches_Utilisees DESC, d.Codart
GO

/* ------------------------------------------------------------
   2. Ceux qui sont mal mappés (N9999 ou NULL) = PRIORITÉ
   ------------------------------------------------------------ */
SELECT
    d.Codart,
    a.Designation,
    COUNT(DISTINCT d.Code_Fiche) AS Nb_Fiches,
    an.Code_Nutriment,
    tc.Libelle
FROM dbo.Detaille_Fiche_Technique d
LEFT JOIN dbo.Nature_article_Cuisine a ON a.Code = d.Codart
LEFT JOIN dbo.Article_Nutrition an ON an.Codart = d.Codart
LEFT JOIN dbo.Table_Composition_Nutritionnelle tc ON tc.Code_Nutriment = an.Code_Nutriment
WHERE an.Code_Nutriment IS NULL OR an.Code_Nutriment = 'N9999'
GROUP BY d.Codart, a.Designation, an.Code_Nutriment, tc.Libelle
ORDER BY Nb_Fiches DESC
GO

/* ------------------------------------------------------------
   3. Aliments DISPONIBLES dans le référentiel CIQUAL
   (pour choisir le bon Code_Nutriment pour chaque article)
   ------------------------------------------------------------ */
SELECT Code_Nutriment, Libelle, Calories_100g, Proteines_100g, Lipides_100g, Glucides_100g, Fibres_100g
FROM dbo.Table_Composition_Nutritionnelle
WHERE Code_Nutriment <> 'N9999'
ORDER BY Libelle
GO