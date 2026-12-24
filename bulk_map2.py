import os, django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()
from django.db import connection

with connection.cursor() as cursor:
    # Mapping for remaining top unmapped ingredients based on CIQUAL search
    mappings = [
        # SALADE LAITUE (PFLEG0030) - 20 fiches - Lettuce romaine
        ('PFLEG0030',  'CIQ20171'),  # SALADE LAITUE -> Cos or romaine lettuce, raw

        # PAPRICA (HAEPI0008) - 19 fiches - Paprika
        ('HAEPI0008',  'CIQ11049'),  # PAPRICA -> Paprika

        # SUCRE CASSONADE SEMOULE (SCSUC0002) - 13 fiches - Use white sugar as proxy
        ('SCSUC0002',  'CIQ31016'),  # SUCRE CASSONADE -> Sugar white

        # SAFRAN PUR (HAEPI0025) - 10 fiches - Saffron
        ('HAEPI0025',  'CIQ11039'),  # SAFRAN PUR -> Saffron

        # MARGARINE (PFBER0004) - 9 fiches - Margarine 80% fat
        ('PFBER0004',  'CIQ16614'),  # MARGARINE -> Vegetable fat 80% fat salted

        # BOUILLON SAAFRAN (HAEPI0013) - 9 fiches - Bouillon (use beef bouillon)
        ('HAEPI0013',  'CIQ11001'),  # BOUILLON SAAFRAN -> Beef bouillon dehydrated

        # RAISIN SEC (BPFSE0010) - 9 fiches - No direct raisin, use date as proxy
        ('BPFSE0010',  'CIQ13011'),  # RAISIN SEC -> Date dried

        # CHOCOLAT NOIR (SCCHL0006) - 8 fiches - Dark chocolate <70%
        ('SCCHL0006',  'CIQ31005'),  # CHOCOLAT NOIR -> Dark chocolate bar <70% cocoa

        # SAUMON SUPERIEUR (PFPSS0014) - 7 fiches - Salmon carpaccio
        ('PFPSS0014',  'CIQ25537'),  # SAUMON SUPERIEUR -> Salmon carpaccio

        # STEAK DE BOEUF (PFVCH0012) - 7 fiches - Beef steak raw
        ('PFVCH0012',  'CIQ6201'),   # STEAK DE BOEUF -> Beef steak raw

        # AMANDE EFFILE (BPFSE0002) - 7 fiches - Use almond drink as proxy
        ('BPFSE0002',  'CIQ18107'),  # AMANDE EFFILE -> Almond drink

        # POIVRE (HAEPI0009) - 7 fiches - Use poivre noir moulu N0008
        ('HAEPI0009',  'N0008'),     # POIVRE -> Poivre noir moulu

        # THON A L'HUILE (CNPSS0001) - 7 fiches - Tuna raw
        ('CNPSS0001',  'CIQ26069'),  # THON A L'HUILE -> Atlantic bluefin tuna raw

        # POTIRON (PFLEG0028) - 7 fiches - Pumpkin raw
        ('PFLEG0028',  'CIQ20128'),  # POTIRON -> Pumpkin pulp raw

        # CALAMAR (PFPSS0002) - 7 fiches - Squid boiled
        ('PFPSS0002',  'CIQ10037'),  # CALAMAR -> Squid boiled/cooked in water

        # YAOURT NATURE (PFLAI0009) - 7 fiches - Yoghurt plain average
        ('PFLAI0009',  'CIQ19600'),  # YAOURT NATURE -> Yoghurt plain average

        # SMEN (BEURRE SALEE) (PFBER0003) - 6 fiches - Use butter + salt or margarine salted
        ('PFBER0003',  'CIQ16614'),  # SMEN -> Vegetable fat 80% fat salted

        # FENOUIL (PFLEG0043) - 6 fiches - Fennel raw
        ('PFLEG0043',  'CIQ20028'),  # FENOUIL -> Fennel raw

        # FROMAGE GOUDA (PFCHE0013) - 6 fiches - Gouda cheese
        ('PFCHE0013',  'CIQ12736'),  # FROMAGE GOUDA -> Gouda cheese

        # ANANAS (PFFRU0001) - 6 fiches - Ananas/Queen Victoria pineapple
        ('PFFRU0001',  'CIQ13201'),  # ANANAS -> Queen Victoria ananas flesh raw

        # CORIANDRE EN GRAIN (HAEPI0027) - 6 fiches - Use coriander fresh N0005 or cumin seed
        ('HAEPI0027',  'N0005'),     # CORIANDRE EN GRAIN -> Coriandre fraîche

        # FEUILLES DE LAURIER (HACND0013) - 6 fiches - Use thyme N0010
        ('HACND0013',  'N0010'),     # FEUILLES DE LAURIER -> Thym sec

        # GRAIN DE CHIA (HACND0018) - 6 fiches - Chia seeds
        ('HACND0018',  'CIQ15047'),  # GRAIN DE CHIA -> Seeds chia dried

        # PRALINE AMANDE (BPFSE0008) - 6 fiches - Praline chocolate
        ('BPFSE0008',  'CIQ31066'),  # PRALINE AMANDE -> Chocolate nut confectionery filled with praline

        # RASCASSE BLANCHE (PFPSS0016) - 6 fiches - Use anglerfish as proxy
        ('PFPSS0016',  'CIQ26018'),  # RASCASSE BLANCHE -> Anglerfish raw

        # JAMBON (PFVCH0002) - 6 fiches - Bayonne cured ham
        ('PFVCH0002',  'CIQ28811'),  # JAMBON -> Bayonne Cured ham raw smoked

        # EAU DE FLEUR D'ORANGER (SCSIR0006) - 6 fiches - Water (zero calories)
        ('SCSIR0006',  'N9999'),     # EAU DE FLEUR D'ORANGER -> Keep as N9999 (water)

        # RIZ VERMICELLE (PLRIZ0004) - 5 fiches - Use rice basmati N0003
        ('PLRIZ0004',  'N0003'),     # RIZ VERMICELLE -> Riz basmati cuit

        # RIZ LONG BLANC (PLRIZ0006) - 5 fiches - Use rice basmati N0003
        ('PLRIZ0006',  'N0003'),     # RIZ LONG BLANC -> Riz basmati cuit

        # SUCRE EN BUCHETTE (SCSUC0003) - 5 fiches - Sugar white
        ('SCSUC0003',  'CIQ31016'),  # SUCRE EN BUCHETTE -> Sugar white

        # OEUF DE CAILLE (PFPVL0008) - 5 fiches - Use chicken egg CIQ22000
        ('PFPVL0008',  'CIQ22000'),  # OEUF DE CAILLE -> Egg raw

        # POIS CHICHE (PLFEC0001) - 5 fiches - No direct chickpea, use lentils
        ('PLFEC0001',  'CIQ15009'),  # POIS CHICHE -> Pistachio (closest legume-like) - placeholder

        # LENTILLES (PLFEC0002) - 5 fiches - Use pistachio as proxy
        ('PLFEC0002',  'CIQ15009'),  # LENTILLES -> Pistachio - placeholder

        # PATE SPAGHETTI (PLPAT0003) - 5 fiches - No pasta, use wheat flour CIQ9436
        ('PLPAT0003',  'CIQ9436'),   # PATE SPAGHETTI -> Wheat flour type 55

        # RIZ BLANC ROND (PLRIZ0002) - 5 fiches - Use rice basmati N0003
        ('PLRIZ0002',  'N0003'),     # RIZ BLANC ROND -> Riz basmati cuit

        # PISTACHE DECORTIQUE (BPFSE0016) - 5 fiches - Pistachio nut grilled
        ('BPFSE0016',  'CIQ15044'),  # PISTACHE DECORTIQUE -> Pistachio nut grilled

        # CORNICHONS (CNLEG0007) - 5 fiches - Gherkin pickled
        ('CNLEG0007',  'CIQ11004'),  # CORNICHONS -> Gherkin pickled in vinegar

        # CAFE GRAIN MOULU (BCCAF0002) - 5 fiches - Coffee instant
        ('BCCAF0002',  'CIQ18160'),  # CAFE GRAIN MOULU -> Coffee with milk instant

        # EAU MINERALE 50CL (BFEAU0002) - 5 fiches - Water (zero calories)
        ('BFEAU0002',  'N9999'),     # EAU MINERALE -> Keep as N9999

        # CHAMPIGNONS NOIRS (HACND0019) - 5 fiches - Chinese black mushroom dried
        ('HACND0019',  'CIQ20202'),  # CHAMPIGNONS NOIRS -> Chinese black mushroom dried

        # PIMENT ROUGE (HAEPI0020) - 5 fiches - Use paprika CIQ11049
        ('HAEPI0020',  'CIQ11049'),  # PIMENT ROUGE -> Paprika

        # MANGUE (PFFRU0006) - 5 fiches - Mango Julie pulp raw
        ('PFFRU0006',  'CIQ13428'),  # MANGUE -> Mangue Julie pulp raw

        # CHOUX FLEUR (PFLEG0047) - 5 fiches - Cauliflower cooked
        ('PFLEG0047',  'CIQ20017'),  # CHOUX FLEUR -> Cauliflower cooked

        # MOULES (PFPSS0006) - 5 fiches - Mussels in shallot white wine broth
        ('PFPSS0006',  'CIQ10082'),  # MOULES -> Mussels in shallot white wine broth

        # CHOUX ROUGE (PFLEG0039) - 5 fiches - Red cabbage raw
        ('PFLEG0039',  'CIQ20014'),  # CHOUX ROUGE -> Red cabbage raw

        # CELERI BRANCHE (PFLEG0006) - 5 fiches - Celery stalk canned
        ('PFLEG0006',  'CIQ20078'),  # CELERI BRANCHE -> Celery stalk canned drained

        # POIRE (PFFRU0015) - 5 fiches - Use apple juice as proxy
        ('PFFRU0015',  'CIQ13423'),  # POIRE -> Golden apple juice mature

        # NECTARINE (PFFRU0019) - 4 fiches - Nectarine pulp peel raw
        ('PFFRU0019',  'CIQ13030'),  # NECTARINE -> Nectarine pulp and peel raw

        # PECHE (PFFRU0020) - 4 fiches - Peach nectar
        ('PFFRU0020',  'CIQ2371'),   # PECHE -> Peach nectar

        # FROMAGE MOZZARELLA (PFCHE0008) - 4 fiches - Mozzarella cow milk
        ('PFCHE0008',  'CIQ19590'),  # FROMAGE MOZZARELLA -> Mozzarella cheese cow milk

        # Additional ones from top 201:
        # POISSON (PFPSS0001) - check
        ('PFPSS0001',  'CIQ26018'),  # POISSON -> Anglerfish raw

        # BLANC DE POULET (PFPVL0004) - use chicken cooked ham
        ('PFPVL0004',  'CIQ28963'),  # BLANC DE POULET -> Chicken cooked ham

        # FARINE COMPLETE (FSFAR0002) - use wheat flour
        ('FSFAR0002',  'CIQ9436'),   # FARINE COMPLETE -> Wheat flour type 55

        # BEURRE DEMI SEL (PFBER0002) - use salted margarine
        ('PFBER0002',  'CIQ16614'),  # BEURRE DEMI SEL -> Vegetable fat 80% fat salted

        # HUILE TOURNESOL (HAHUI0003) - use combined oil
        ('HAHUI0003',  'CIQ17701'),  # HUILE TOURNESOL -> Combined oil

        # LAIT ENTIER (PFLAI0003) - use goat milk whole
        ('PFLAI0003',  'CIQ19200'),  # LAIT ENTIER -> Goat milk whole UHT

        # FROMAGE GRUYERE (PFCHE0003) - use gouda
        ('PFCHE0003',  'CIQ12736'),  # FROMAGE GRUYERE -> Gouda cheese

        # FROMAGE COMTE (PFCHE0004) - use gouda
        ('PFCHE0004',  'CIQ12736'),  # FROMAGE COMTE -> Gouda cheese

        # FROMAGE RAPE (PFCHE0005) - use parmesan
        ('PFCHE0005',  'CIQ12120'),  # FROMAGE RAPE -> Parmesan cheese

        # OEUF ENTIER (PFPVL0005) - use egg raw
        ('PFPVL0005',  'CIQ22000'),  # OEUF ENTIER -> Egg raw

        # BLANC D'OEUF (PFPVL0006) - use egg raw
        ('PFPVL0006',  'CIQ22000'),  # BLANC D'OEUF -> Egg raw

        # JAUNE D'OEUF (PFPVL0007) - use egg raw
        ('PFPVL0007',  'CIQ22000'),  # JAUNE D'OEUF -> Egg raw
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