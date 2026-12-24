/* ============================================================
   MAPPING EN MASSE : Article_Nutrition (Codart -> Code_Nutriment CIQUAL)
   À exécuter APRÈS avoir importé le VRAI CIQUAL (python manage.py import_ciqual ...)
   ============================================================ */

USE [GClinique_MarocOLIV]
GO

/* ------------------------------------------------------------
   1. Voir ce qui existe dans CIQUAL pour choisir les bons codes
   ------------------------------------------------------------ */
-- Recherche par mots-clés (adapter selon tes besoins)
SELECT Code_Nutriment, Libelle, Calories_100g, Proteines_100g, Lipides_100g, Glucides_100g, Fibres_100g
FROM dbo.Table_Composition_Nutritionnelle
WHERE Libelle LIKE '%chocolat%' OR Libelle LIKE '%cacao%' OR Libelle LIKE '%farine%'
   OR Libelle LIKE '%oeuf%' OR Libelle LIKE '%sucre%' OR Libelle LIKE '%beurre%'
   OR Libelle LIKE '%cr%me%' OR Libelle LIKE '%coco%' OR Libelle LIKE '%sel%'
ORDER BY Libelle;
GO

/* ------------------------------------------------------------
   2. Lister tous les Codart distincts utilisés dans les fiches
   (pour savoir quels articles mapper)
   ------------------------------------------------------------ */
SELECT
    d.Codart,
    a.Designation,
    COUNT(DISTINCT d.Code_Fiche) AS Nb_Fiches,
    an.Code_Nutriment AS Mapping_Actuel,
    tc.Libelle AS Aliment_Actuel
FROM dbo.Detaille_Fiche_Technique d
LEFT JOIN dbo.Nature_article_Cuisine a ON a.Code = d.Codart
LEFT JOIN dbo.Article_Nutrition an ON an.Codart = d.Codart
LEFT JOIN dbo.Table_Composition_Nutritionnelle tc ON tc.Code_Nutriment = an.Code_Nutriment
GROUP BY d.Codart, a.Designation, an.Code_Nutriment, tc.Libelle
ORDER BY Nb_Fiches DESC, d.Codart;
GO

/* ------------------------------------------------------------
   3. MAPPING MANUEL - À ADAPTER selon les VRAIS codes CIQUAL trouvés à l'étape 1
   Remplace les 'CIQxxxxx' par les VRAIS codes trouvés dans Table_Composition_Nutritionnelle
   ------------------------------------------------------------ */

-- D'abord, supprimer les mappings existants (tous sur N9999)
DELETE FROM dbo.Article_Nutrition WHERE Code_Nutriment = 'N9999';
GO

-- Exemple de mapping (REMPLACE les codes CIQxxxxx par les VRAIS codes trouvés) :
INSERT INTO dbo.Article_Nutrition (Codart, Code_Nutriment) VALUES
-- Cacao / Chocolat
('BPAPA0007',  'CIQxxxx'),  -- POUDRE DE CACAO -> trouver "Cacao, poudre" dans CIQUAL
('SCCHL0002',  'CIQxxxx'),  -- CHOCOLAT COUVERTURE -> "Chocolat noir" ou "Chocolat de couverture"
('SCCHL0009',  'CIQxxxx'),  -- CHOCOLAT DE COUVERTURE NOIR -> "Chocolat noir 70%"

-- Farines / Céréales
('FSFAR0001',  'CIQxxxx'),  -- FARINE BLANCHE FLEUR -> "Farine de blé, type 55" ou "Farine de blé tendre"

-- Fruits secs / Oléagineux
('BPFSE0012',  'CIQxxxx'),  -- NOIX DE COCO RAPE -> "Noix de coco, sèche" ou "Noix de coco râpée"

-- Produits laitiers
('PFBER0001',  'CIQxxxx'),  -- BEURRE EN VRAC -> "Beurre" (déjà N0006 dans les 10 exemples, mais vérifier le VRAI CIQUAL)
('PFLAI0004',  'CIQxxxx'),  -- CREME FRAICHE PATISSERIE -> "Crème fraîche épaisse 30% MG" ou "Crème liquide 30%"

-- Œufs
('PFPVL0001',  'CIQxxxx'),  -- OEUF POULET -> "Œuf de poule, entier, cru"

-- Sucres
('SCSUC0006',  'CIQxxxx'),  -- SUCRE SEMOULE -> "Sucre blanc" ou "Saccharose"

-- Sel (déjà bon : N0007)
('HAEPI0010',  'N0007');    -- SEL -> Sel (N0007 existe dans les exemples de base)
GO

/* ------------------------------------------------------------
   4. VÉRIFICATION : confirmer que tous les articles sont mappés
   ------------------------------------------------------------ */
SELECT
    d.Codart,
    a.Designation,
    an.Code_Nutriment,
    tc.Libelle AS Aliment_CIQUAL,
    tc.Calories_100g, tc.Proteines_100g, tc.Lipides_100g, tc.Glucides_100g, tc.Fibres_100g
FROM dbo.Detaille_Fiche_Technique d
LEFT JOIN dbo.Nature_article_Cuisine a ON a.Code = d.Codart
LEFT JOIN dbo.Article_Nutrition an ON an.Codart = d.Codart
LEFT JOIN dbo.Table_Composition_Nutritionnelle tc ON tc.Code_Nutriment = an.Code_Nutriment
WHERE d.Code_Fiche = 'FT000001'
ORDER BY d.Codart;
GO

/* ------------------------------------------------------------
   5. TEST FINAL : relancer le diagnostic Python
   ------------------------------------------------------------ */
-- python diagnostic_nutrition.py