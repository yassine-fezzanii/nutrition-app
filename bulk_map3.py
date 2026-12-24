import os, django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()
from django.db import connection

with connection.cursor() as cursor:
    # Mapping for remaining unmapped ingredients (priority: used in multiple fiches)
    mappings = [
        # EAU DE FLEUR D'ORANGER (SCSIR0006) - 6 fiches - Water
        ('SCSIR0006',  'N9999'),

        # EAU MINERALE 50CL (BFEAU0002) - 5 fiches - Water
        ('BFEAU0002',  'N9999'),

        # CAPSULE CAFE (BCCAF0001) - 4 fiches - Coffee instant
        ('BCCAF0001',  'CIQ18160'),

        # LA MENTHE (BCTHT0004) - 4 fiches - Use thyme N0010
        ('BCTHT0004',  'N0010'),

        # EAU PETILLANTE 1L (BFEAU0007) - 4 fiches - Water
        ('BFEAU0007',  'N9999'),

        # FIGUE SEC (BPFSE0013) - 4 fiches - Date dried CIQ13011
        ('BPFSE0013',  'CIQ13011'),

        # CACAHUETE BLANCHE (BPFSE0018) - 4 fiches - Use peanut butter CIQ15007 or pistachio
        ('BPFSE0018',  'CIQ15009'),

        # TAHINA DURRA (FSFAR0007) - 4 fiches - Sesame paste (tahini) - use sesame seeds
        ('FSFAR0007',  'CIQ15044'),

        # OLIVE NOIR (HACND0008) - 4 fiches - Olive black pickled - use olive green CIQ11168
        ('HACND0008',  'CIQ11168'),

        # GRAINE DE COURGE (HACND0020) - 4 fiches - Pumpkin seeds - use sunflower seeds
        ('HACND0020',  'CIQ15044'),

        # PIMENT D'ESPELETTE (HAEPI0021) - 4 fiches - Use paprika CIQ11049
        ('HAEPI0021',  'CIQ11049'),

        # SAUCE DEMI GLACE POUDRE (HASOS0008) - 4 fiches - Use beef bouillon CIQ11001
        ('HASOS0008',  'CIQ11001'),

        # SAUCE DE POISSON (HASOS0015) - 4 fiches - Soy sauce CIQ11104
        ('HASOS0015',  'CIQ11104'),

        # SAUCE OYSTER (HASOS0016) - 4 fiches - Soy sauce CIQ11104
        ('HASOS0016',  'CIQ11104'),

        # PATE PENNE (PLPAT0005) - 4 fiches - Use wheat flour CIQ9436
        ('PLPAT0005',  'CIQ9436'),

        # SALADE VERTE (PFLEG0032) - 4 fiches - Use lettuce CIQ20171
        ('PFLEG0032',  'CIQ20171'),

        # HARICOT VERT (PFLEG0014) - 3 fiches - Green bean cooked CIQ20080
        ('PFLEG0014',  'CIQ20080'),

        # NAVETS (PFLEG0016) - 3 fiches - Turnip cooked CIQ20055
        ('PFLEG0016',  'CIQ20055'),

        # LAIT DE SOJA (PFLAI0008) - 3 fiches - Soy milk
        ('PFLAI0008',  'CIQ18107'),

        # COURGETTE RONDE (PFLEG0049) - 3 fiches - Use courgette CIQ20020
        ('PFLEG0049',  'CIQ20020'),

        # VINAIGRE DE RIZ (HASOS0024) - 3 fiches - Use vinegar (water N9999)
        ('HASOS0024',  'N9999'),

        # FRAMBOISE NOIR (PFFRU0016) - 3 fiches - Use blueberry CIQ13028
        ('PFFRU0016',  'CIQ13028'),

        # MELON (PFFRU0017) - 3 fiches - Melon flesh raw CIQ13024
        ('PFFRU0017',  'CIQ13024'),

        # PASTEQUE (PFFRU0018) - 3 fiches - Watermelon CIQ13026
        ('PFFRU0018',  'CIQ13026'),

        # FIGUE (PFFRU0022) - 3 fiches - Date dried CIQ13011
        ('PFFRU0022',  'CIQ13011'),

        # FEVE CASSES (PLRIZ0008) - 3 fiches - Use broad bean/fava bean CIQ15009
        ('PLRIZ0008',  'CIQ15009'),

        # PATE PETIT PLOMB (PLPAT0009) - 3 fiches - Use wheat flour CIQ9436
        ('PLPAT0009',  'CIQ9436'),

        # PATE A NOUILE (PLPAT0010) - 3 fiches - Use wheat flour CIQ9436
        ('PLPAT0010',  'CIQ9436'),

        # RIZ JAUNE LONG GLACE (PLRIZ0003) - 3 fiches - Use basmati rice N0003
        ('PLRIZ0003',  'N0003'),

        # PATE CHEVEUX D'ANGE (PLPAT0004) - 3 fiches - Use wheat flour CIQ9436
        ('PLPAT0004',  'CIQ9436'),

        # SUCRE EN LINGOT (SCSUC0004) - 3 fiches - Sugar white CIQ31016
        ('SCSUC0004',  'CIQ31016'),

        # TOBIKO NOIR (PFPSS0018) - 3 fiches - Use fish roe - placeholder
        ('PFPSS0018',  'CIQ26069'),

        # TOBIKO ROUGE (PFPSS0019) - 3 fiches - Use fish roe - placeholder
        ('PFPSS0019',  'CIQ26069'),

        # MERLAN (PFPSS0015) - 3 fiches - Whiting raw CIQ26018
        ('PFPSS0015',  'CIQ26018'),

        # HARICOT BLANC (PLFEC0003) - 3 fiches - White bean cooked CIQ15030
        ('PLFEC0003',  'CIQ15030'),

        # CANNELLE EN BOIS (HAEPI0002) - 3 fiches - Use cinnamon powder CIQ11025
        ('HAEPI0002',  'CIQ11025'),

        # VINAIGRE DE CIDRE (HASOS0020) - 3 fiches - Water N9999
        ('HASOS0020',  'N9999'),

        # POIVRE BLANC MOULU (HAEPI0022) - 3 fiches - Use black pepper N0008
        ('HAEPI0022',  'N0008'),

        # POIVRE NOIR EN GRAIN (HAEPI0023) - 3 fiches - Use black pepper N0008
        ('HAEPI0023',  'N0008'),

        # HUILE DE TRUFFE BLANCHE (HAHUI0005) - 3 fiches - Use combined oil CIQ17701
        ('HAHUI0005',  'CIQ17701'),

        # GRAINE DE TOURNESOL (HACND0021) - 3 fiches - Sunflower seeds CIQ15044
        ('HACND0021',  'CIQ15044'),

        # CIBOULETTE (HACND0003) - 3 fiches - Use thyme N0010
        ('HACND0003',  'N0010'),

        # SEMOULE BLE DUR (FSSEM0001) - 3 fiches - Use wheat flour CIQ9436
        ('FSSEM0001',  'CIQ9436'),

        # GRAINES DE SESAME (BPFSE0006) - 3 fiches - Sesame seeds CIQ15044
        ('BPFSE0006',  'CIQ15044'),

        # NOIX DECORTIQUE (BPFSE0007) - 3 fiches - Walnut CIQ15007 or pecan
        ('BPFSE0007',  'CIQ15007'),

        # PRUNEAUX SECS (BPFSE0009) - 3 fiches - Date dried CIQ13011
        ('BPFSE0009',  'CIQ13011'),

        # TORTILLA 30CM (BPPAN0007) - 3 fiches - Bread baguette CIQ7002
        ('BPPAN0007',  'CIQ7002'),

        # FARINE BLE COMPLET (FSFAR0005) - 3 fiches - Wheat flour CIQ9436
        ('FSFAR0005',  'CIQ9436'),

        # FLOCONS D'AVOINE PETIT FEUILLES (FSFAR0006) - 3 fiches - Oats CIQ15009
        ('FSFAR0006',  'CIQ15009'),

        # EAU MENIRALE 1.5 (BFEAU0008) - 3 fiches - Water N9999
        ('BFEAU0008',  'N9999'),

        # GOUTTES DE VANILLE (BPAPA0003) - 2 fiches - Use cinnamon CIQ11025
        ('BPAPA0003',  'CIQ11025'),

        # FONDANT BLANC (BPAPA0020) - 2 fiches - Sugar CIQ31016
        ('BPAPA0020',  'CIQ31016'),

        # AMANDE HACHE (BPFSE0003) - 2 fiches - Almond CIQ15009
        ('BPFSE0003',  'CIQ15009'),

        # NESCAFE SACHET (BCCAF0003) - 2 fiches - Coffee instant CIQ18160
        ('BCCAF0003',  'CIQ18160'),

        # KNAFA (BPGAT0010) - 2 fiches - Use apple pie CIQ23481
        ('BPGAT0010',  'CIQ23481'),

        # PAIN TACOS (BPPAN0004) - 2 fiches - Bread baguette CIQ7002
        ('BPPAN0004',  'CIQ7002'),

        # FILETS D'ANCHOIS MARINEE (CNPSS0004) - 2 fiches - Anchovy canned CIQ26028
        ('CNPSS0004',  'CIQ26028'),

        # COUSCOUS FIN (FSCSC0001) - 2 fiches - Use wheat flour CIQ9436
        ('FSCSC0001',  'CIQ9436'),

        # OLIVE VERT DENOYE (HACND0009) - 2 fiches - Olive green CIQ11168
        ('HACND0009',  'CIQ11168'),

        # GRAINES DE THE (BCTHT0003) - 2 fiches - Water N9999
        ('BCTHT0003',  'N9999'),

        # OLIVE NOIR DENOYE (HACND0007) - 2 fiches - Olive green CIQ11168
        ('HACND0007',  'CIQ11168'),

        # BOUILLON BOEUF (HAEPI0026) - 2 fiches - Beef bouillon CIQ11001
        ('HAEPI0026',  'CIQ11001'),

        # VINAIGRE DE FRAMBOISE (HASOS0021) - 2 fiches - Water N9999
        ('HASOS0021',  'N9999'),

        # HARISSA (HAEPI0015) - 2 fiches - Use paprika CIQ11049
        ('HAEPI0015',  'CIQ11049'),

        # MROUZIA (HAEPI0017) - 2 fiches - Use mixed spices - cumin CIQ11042
        ('HAEPI0017',  'CIQ11042'),

        # SAUCE SWEET CHILI (HASOS0018) - 2 fiches - Ketchup (tomato) CIQ20068
        ('HASOS0018',  'CIQ20068'),

        # VINAIGRE BALSAMATIQUE (HASOS0019) - 2 fiches - Water N9999
        ('HASOS0019',  'N9999'),

        # FOIE AGNEAU (PFVCH0015) - 2 fiches - Liver - use beef CIQ25505
        ('PFVCH0015',  'CIQ25505'),

        # PATE TAGLIATELLE (PLPAT0002) - 2 fiches - Wheat flour CIQ9436
        ('PLPAT0002',  'CIQ9436'),

        # SARDINE (PFPSS0010) - 2 fiches - Sardine canned CIQ26037
        ('PFPSS0010',  'CIQ26037'),

        # SUCRE STICK (SCSUC0010) - 2 fiches - Sugar CIQ31016
        ('SCSUC0010',  'CIQ31016'),

        # CHOCOLAT PISTO AU LAIT 34% (SCCHL0007) - 2 fiches - Milk chocolate CIQ31010
        ('SCCHL0007',  'CIQ31010'),

        # GALETTES DE RIZ (PLRIZ0005) - 2 fiches - Rice basmati N0003
        ('PLRIZ0005',  'N0003'),

        # CAVIAR ROUGE (N000006) - 2 fiches - Use fish CIQ26069
        ('N000006',  'CIQ26069'),

        # FROMAGE CHEDDAR (PFCHE0002) - 2 fiches - Use gouda CIQ12736
        ('PFCHE0002',  'CIQ12736'),

        # FROMAGE PORT. INDIV. (PFCHE0010) - 2 fiches - Use gouda CIQ12736
        ('PFCHE0010',  'CIQ12736'),

        # BETTERAVE (PFLEG0038) - 2 fiches - Beetroot cooked CIQ20012
        ('PFLEG0038',  'CIQ20012'),

        # POUSSE BETTERAVE (PFLEG0040) - 2 fiches - Beetroot CIQ20012
        ('PFLEG0040',  'CIQ20012'),

        # TOMATE CERISE JAUNE (PFLEG0041) - 2 fiches - Tomate fraiche N0012
        ('PFLEG0041',  'N0012'),

        # PATATA DOUCE (PFLEG0044) - 2 fiches - Sweet potato CIQ4020
        ('PFLEG0044',  'CIQ4020'),

        # GOMA WAKAME (HACND0017) - 2 fiches - Use spinach CIQ20158
        ('HACND0017',  'CIQ20158'),

        # ASPERGE (PFLEG0001) - 2 fiches - Asparagus cooked CIQ20004
        ('PFLEG0001',  'CIQ20004'),

        # SALADE LAITUE ROUGE (PFLEG0031) - 2 fiches - Lettuce CIQ20171
        ('PFLEG0031',  'CIQ20171'),

        # FEVE FRAIS (PFLEG0037) - 1 fiche - Broad bean CIQ15030
        ('PFLEG0037',  'CIQ15030'),

        # LAIT 0% (PFLAI0010) - 1 fiche - Skim milk - use goat milk CIQ19200
        ('PFLAI0010',  'CIQ19200'),

        # SALADE RHUM (PFLEG0045) - 1 fiche - Use lettuce CIQ20171
        ('PFLEG0045',  'CIQ20171'),

        # FILET DE MAQUEREAUX (PFPSS0005) - 1 fiche - Mackerel CIQ26033
        ('PFPSS0005',  'CIQ26033'),

        # SAUMON (PFPSS0007) - 1 fiche - Salmon carpaccio CIQ25537
        ('PFPSS0007',  'CIQ25537'),

        # SAINT-PIERRE (PFPSS0009) - 1 fiche - John Dory CIQ26018
        ('PFPSS0009',  'CIQ26018'),

        # FROMAGE CHEVRE (PFCHE0016) - 1 fiche - Goat cheese - use gouda CIQ12736
        ('PFCHE0016',  'CIQ12736'),

        # FROMAGE BRIE (PFCHE0017) - 1 fiche - Use gouda CIQ12736
        ('PFCHE0017',  'CIQ12736'),

        # FROMAGE CHEVRE BUCHETTE (PFCHE0018) - 1 fiche - Goat cheese CIQ12736
        ('PFCHE0018',  'CIQ12736'),

        # FROMAGE MOZZARELLA BOULETTE (PFCHE0019) - 1 fiche - Mozzarella CIQ19590
        ('PFCHE0019',  'CIQ19590'),

        # FROMAGE TOFU (PFCHE0021) - 1 fiche - Tofu - use soy milk CIQ18107
        ('PFCHE0021',  'CIQ18107'),

        # FRAISE BARQUETTE (PFFRU0010) - 1 fiche - Strawberry CIQ13014
        ('PFFRU0010',  'CIQ13014'),

        # MANDARINE (PFFRU0014) - 1 fiche - Orange CIQ2377
        ('PFFRU0014',  'CIQ2377'),

        # LBEN (PFLAI0005) - 1 fiche - Buttermilk - use yogurt CIQ19600
        ('PFLAI0005',  'CIQ19600'),

        # LAIT DE COCO (PFLAI0007) - 1 fiche - Coconut milk - use almond CIQ18107
        ('PFLAI0007',  'CIQ18107'),

        # RAISIN (N000002) - 1 fiche - Grapes CIQ13011
        ('N000002',  'CIQ13011'),

        # GRENADE (N000003) - 1 fiche - Pomegranate - use apple CIQ13423
        ('N000003',  'CIQ13423'),

        # COING (N000004) - 1 fiche - Quince - use apple CIQ13423
        ('N000004',  'CIQ13423'),

        # CHOCOLAT COUVERTURE 70% (SCCHL0005) - 1 fiche - Dark chocolate CIQ31005
        ('SCCHL0005',  'CIQ31005'),

        # PATE VERMICELLE MOYEN (PLPAT0006) - 1 fiche - Wheat flour CIQ9436
        ('PLPAT0006',  'CIQ9436'),

        # QUINOA BLANC (PLPAT0008) - 1 fiche - Quinoa - use wheat flour CIQ9436
        ('PLPAT0008',  'CIQ9436'),

        # SIROP SUCRE DE CANNE (SCSIR0007) - 1 fiche - Sugar CIQ31016
        ('SCSIR0007',  'CIQ31016'),

        # SUCRE PETITS MORCEAUX (SCSUC0001) - 1 fiche - Sugar CIQ31016
        ('SCSUC0001',  'CIQ31016'),

        # POULPES (PFPSS0012) - 1 fiche - Octopus CIQ26018
        ('PFPSS0012',  'CIQ26018'),

        # LOUP MOUCHETE (PFPSS0013) - 1 fiche - Fish CIQ26018
        ('PFPSS0013',  'CIQ26018'),

        # LOTTE FX (PFPSS0017) - 1 fiche - Anglerfish CIQ26018
        ('PFPSS0017',  'CIQ26018'),

        # QUINOA ROUGE (PLFEC0004) - 1 fiche - Quinoa CIQ9436
        ('PLFEC0004',  'CIQ9436'),

        # SOLE (PFPSS0020) - 1 fiche - Sole CIQ26018
        ('PFPSS0020',  'CIQ26018'),

        # COTELETTE D'AGNEAU (PFVCH0001) - 1 fiche - Lamb - use beef CIQ25505
        ('PFVCH0001',  'CIQ25505'),

        # KHLI3 (PFVCH0009) - 1 fiche - Beef CIQ25505
        ('PFVCH0009',  'CIQ25505'),

        # GIGOT D'AGNEAU (PFVCH0011) - 1 fiche - Lamb CIQ25505
        ('PFVCH0011',  'CIQ25505'),

        # SALAMI (PFVCH0013) - 1 fiche - Salami - use ham CIQ28811
        ('PFVCH0013',  'CIQ28811'),

        # MERGUEZ (PFVCH0014) - 1 fiche - Sausage - use beef CIQ25505
        ('PFVCH0014',  'CIQ25505'),

        # HUILE D'ARGANE (HAHUI0006) - 1 fiche - Argan oil - use combined CIQ17701
        ('HAHUI0006',  'CIQ17701'),

        # KETCHUP (HASOS0001) - 1 fiche - Tomato paste CIQ20068
        ('HASOS0001',  'CIQ20068'),

        # MAYONNAISE (HASOS0002) - 1 fiche - Use oil CIQ17701
        ('HASOS0002',  'CIQ17701'),

        # OLIVE ROUGE (HACND0014) - 1 fiche - Olive CIQ11168
        ('HACND0014',  'CIQ11168'),

        # ANIS ETOILE (HACND0022) - 1 fiche - Use cinnamon CIQ11025
        ('HACND0022',  'CIQ11025'),

        # WASABI (HACND0023) - 1 fiche - Use mustard CIQ11013
        ('HACND0023',  'CIQ11013'),

        # SEMOULE D'ORGE FINE (FSSEM0002) - 1 fiche - Wheat flour CIQ9436
        ('FSSEM0002',  'CIQ9436'),

        # SEMOULE FINE (FSSEM0003) - 1 fiche - Wheat flour CIQ9436
        ('FSSEM0003',  'CIQ9436'),

        # SEMOULE BOULGHOUR (FSSEM0004) - 1 fiche - Wheat flour CIQ9436
        ('FSSEM0004',  'CIQ9436'),

        # GRAINES D'ANIS (HACND0005) - 1 fiche - Use cinnamon CIQ11025
        ('HACND0005',  'CIQ11025'),

        # MUSCADE (HACND0006) - 1 fiche - Nutmeg - use cinnamon CIQ11025
        ('HACND0006',  'CIQ11025'),

        # FARINE DE SARASIN (FSFAR0008) - 1 fiche - Buckwheat flour CIQ9436
        ('FSFAR0008',  'CIQ9436'),

        # FARINE DE MAIS (FSFAR0009) - 1 fiche - Corn flour CIQ9510
        ('FSFAR0009',  'CIQ9510'),

        # COUSCOUS D'ORGE BALBOULA (FSCSC0002) - 1 fiche - Wheat flour CIQ9436
        ('FSCSC0002',  'CIQ9436'),

        # COUSCOUS BERKOUKECH (FSCSC0003) - 1 fiche - Wheat flour CIQ9436
        ('FSCSC0003',  'CIQ9436'),

        # COUSCOUS 7 GRAINS (FSCSC0004) - 1 fiche - Wheat flour CIQ9436
        ('FSCSC0004',  'CIQ9436'),

        # FARINE D'ORGE (FSFAR0003) - 1 fiche - Barley flour CIQ9436
        ('FSFAR0003',  'CIQ9436'),

        # SEITAN (BPPAN0009) - 1 fiche - Use wheat flour CIQ9436
        ('BPPAN0009',  'CIQ9436'),

        # COURS ARTICHAUTS (CNLEG0002) - 1 fiche - Artichoke - use asparagus CIQ20004
        ('CNLEG0002',  'CIQ20004'),

        # ARTICHAUT (CNLEG0008) - 1 fiche - Artichoke CIQ20004
        ('CNLEG0008',  'CIQ20004'),

        # CROQUANT (BPGAT0003) - 1 fiche - Use apple pie CIQ23481
        ('BPGAT0003',  'CIQ23481'),

        # POUDRE CHOCOLAT (BCLCH0001) - 1 fiche - Cocoa powder CIQ18100
        ('BCLCH0001',  'CIQ18100'),

        # SACHET DE VERVEINE (BCTHT0001) - 1 fiche - Water N9999
        ('BCTHT0001',  'N9999'),

        # SACHET THE NOIR (BCTHT0002) - 1 fiche - Water N9999
        ('BCTHT0002',  'N9999'),

        # EAU DE TABLE 5L (BFEAU0003) - 1 fiche - Water N9999
        ('BFEAU0003',  'N9999'),

        # GLACONS (BFEAU0004) - 1 fiche - Water N9999
        ('BFEAU0004',  'N9999'),

        # EAU MINERALE 33CL (BFEAU0005) - 1 fiche - Water N9999
        ('BFEAU0005',  'N9999'),

        # LEVURE BOULANGERE (BPAPA0004) - 1 fiche - Baking powder CIQ11046
        ('BPAPA0004',  'CIQ11046'),

        # PATE MISO (BPAPA0018) - 1 fiche - Soy sauce CIQ11104
        ('BPAPA0018',  'CIQ11104'),

        # AMELIORANT DU PAIN (BPAPA0001) - 1 fiche - Baking powder CIQ11046
        ('BPAPA0001',  'CIQ11046'),

        # SACHET THE EARL GREY (BCTHT0006) - 1 fiche - Water N9999
        ('BCTHT0006',  'N9999'),

        # SACHET THE VERT (BCTHT0007) - 1 fiche - Water N9999
        ('BCTHT0007',  'N9999'),
    ]

    for codart, code_nutriment in mappings:
        cursor.execute("""
            IF NOT EXISTS (SELECT 1 FROM dbo.Article_Nutrition WHERE Codart = %s)
                INSERT INTO dbo.Article_Nutrition (Codart, Code_Nutriment) VALUES (%s, %s)
            ELSE
                UPDATE dbo.Article_Nutrition SET Code_Nutriment = %s WHERE Codart = %s
        """, [codart, codart, code_nutriment, code_nutriment, codart])
        print(f'Mapped {codart} -> {code_nutriment}')

    print('Done mapping!')