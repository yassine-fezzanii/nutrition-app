/* ============================================================
   MAPPING AUTOMATIQUE PAR MOTS-CLÉS (optionnel, à tester après import CIQUAL réel)
   ============================================================ */

USE [GClinique_MarocOLIV]
GO

/*
   Cette approche tente de matcher automatiquement Codart -> CIQUAL
   en cherchant des mots-clés dans les libellés.
   NE FONCTIONNE QUE si le VRAI CIQUAL est importé (pas les placeholders "Ingredient X").
*/

-- 1. Créer une table de correspondance mots-clés -> Code_Nutriment CIQUAL
--    À ADAPTER selon les VRAIS libellés CIQUAL trouvés
IF OBJECT_ID('tempdb..#KeywordMap') IS NOT NULL DROP TABLE #KeywordMap;
CREATE TABLE #KeywordMap (
    MotCle NVARCHAR(50),
    Code_Nutriment_Cible NVARCHAR(10),
    Priorite INT  -- plus bas = plus prioritaire
);

-- Exemples de règles (À REMPLIR après avoir vu les VRAIS libellés CIQUAL) :
INSERT INTO #KeywordMap (MotCle, Code_Nutriment_Cible, Priorite) VALUES
-- Chocolat / Cacao
('chocolat noir', 'CIQxxxx', 1),
('chocolat', 'CIQxxxx', 2),
('cacao', 'CIQxxxx', 1),

-- Farine
('farine de bl', 'CIQxxxx', 1),
('farine', 'CIQxxxx', 2),

-- Œufs
('oeuf de poule', 'CIQxxxx', 1),
('oeuf', 'CIQxxxx', 2),

-- Sucre
('sucre blanc', 'CIQxxxx', 1),
('sucre', 'CIQxxxx', 2),

-- Beurre
('beurre', 'CIQxxxx', 1),

-- Crème
('crème fraîche', 'CIQxxxx', 1),
('crème', 'CIQxxxx', 2),

-- Coco
('noix de coco', 'CIQxxxx', 1),
('coco', 'CIQxxxx', 2),

-- Sel (déjà fait)
('sel', 'N0007', 1);

-- 2. Appliquer le mapping automatique pour les articles NON encore mappés
;WITH ToMap AS (
    SELECT
        d.Codart,
        a.Designation,
        an.Code_Nutriment AS CurrentMapping
    FROM dbo.Detaille_Fiche_Technique d
    LEFT JOIN dbo.Nature_article_Cuisine a ON a.Code = d.Codart
    LEFT JOIN dbo.Article_Nutrition an ON an.Codart = d.Codart
    WHERE an.Code_Nutriment IS NULL OR an.Code_Nutriment = 'N9999'
    GROUP BY d.Codart, a.Designation, an.Code_Nutriment
),
BestMatch AS (
    SELECT
        tm.Codart,
        tm.Designation,
        km.Code_Nutriment_Cible,
        km.Priorite,
        ROW_NUMBER() OVER (PARTITION BY tm.Codart ORDER BY km.Priorite) AS rn
    FROM ToMap tm
    JOIN #KeywordMap km ON tm.Designation LIKE '%' + km.MotCle + '%'
    WHERE km.Code_Nutriment_Cible IN (SELECT Code_Nutriment FROM dbo.Table_Composition_Nutritionnelle)
)
INSERT INTO dbo.Article_Nutrition (Codart, Code_Nutriment)
SELECT Codart, Code_Nutriment_Cible
FROM BestMatch
WHERE rn = 1
  AND Codart NOT IN (SELECT Codart FROM dbo.Article_Nutrition WHERE Code_Nutriment <> 'N9999');

-- 3. Résultat : articles mappés automatiquement
SELECT
    an.Codart,
    a.Designation,
    an.Code_Nutriment,
    tc.Libelle AS Aliment_CIQUAL
FROM dbo.Article_Nutrition an
JOIN dbo.Nature_article_Cuisine a ON a.Code = an.Codart
JOIN dbo.Table_Composition_Nutritionnelle tc ON tc.Code_Nutriment = an.Code_Nutriment
WHERE an.Code_Nutriment <> 'N9999'
ORDER BY an.Codart;

-- 4. Articles RESTANTS non mappés (à faire manuellement)
SELECT
    d.Codart,
    a.Designation
FROM dbo.Detaille_Fiche_Technique d
LEFT JOIN dbo.Nature_article_Cuisine a ON a.Code = d.Codart
LEFT JOIN dbo.Article_Nutrition an ON an.Codart = d.Codart
WHERE an.Codart IS NULL OR an.Code_Nutriment = 'N9999'
GROUP BY d.Codart, a.Designation;
GO