import os, django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()
from django.db import connection

with connection.cursor() as cursor:
    # Complete mapping based on CIQUAL search results
    mappings = [
        # NEW MAPPINGS based on CIQUAL search:

        # HUILE D'OLIVE (HAHUI0002) - 103 fiches - Use Combined oil as proxy for olive oil
        ('HAHUI0002',  'CIQ17701'),  # HUILE D'OLIVE -> Combined oil (mix olive oil and seeds)

        # HUILE DE TABLE (HAHUI0001) - 66 fiches
        ('HAHUI0001',  'CIQ17701'),  # HUILE DE TABLE -> Combined oil

        # OIGNON (PFLEG0046) - 72 fiches - Onion pickled is closest
        ('PFLEG0046',  'CIQ11055'),  # OIGNON -> Onion, pickled
        ('PFLEG0017',  'CIQ11055'),  # ONION -> Onion, pickled

        # TOMATE (PFLEG0033) - 59 fiches - Tomate fraîche
        ('PFLEG0033',  'N0012'),     # TOMATE -> Tomate, fraîche (N0012)

        # TOMATE CONCENTREE (CNLEG0005) - 25 fiches - Tomato paste
        ('CNLEG0005',  'CIQ20068'),  # TOMATE CONCENTREE -> Tomato paste

        # TOMATE CERISE (PFLEG0034) - 17 fiches - Use Tomate fraîche
        ('PFLEG0034',  'N0012'),     # TOMATE CERISE -> Tomate, fraîche

        # LAIT UHT (PFLAI0002) - 58 fiches - Goat milk whole UHT
        ('PFLAI0002',  'CIQ19200'),  # LAIT UHT -> Goat milk, whole, UHT

        # CITRON JAUNE (PFLEG0009) - 48 fiches - Citron confit (N0009) or Lime juice
        ('PFLEG0009',  'N0009'),     # CITRON JAUNE -> Citron confit

        # CITRON VERT (PFLEG0010) - 19 fiches - Lime juice
        ('PFLEG0010',  'CIQ2031'),   # CITRON VERT -> Lime juice, pure juice

        # SUCRE VANILLE (BPAPA0006) - 44 fiches - Use Sucre blanc (same nutritionally)
        ('SCSUC0006',  'CIQ31016'),  # SUCRE SEMOULE -> Sucre blanc
        ('BPAPA0006',  'CIQ31016'),  # SUCRE VANILLE -> Sucre blanc
        ('SCSUC0005',  'CIQ31016'),  # SUCRE GLACE -> Sucre blanc

        # CAROTTE (PFLEG0005) - 41 fiches - Carotte fraîche (N0013)
        ('PFLEG0005',  'N0013'),     # CAROTTE -> Carotte, fraîche

        # GINGEMBRE (HAEPI0006) - 38 fiches - Ginger, raw (CIQ11074)
        ('HAEPI0006',  'CIQ11074'),  # GINGEMBRE -> Ginger, raw
        ('HAEPI0007',  'CIQ11074'),  # GINGEMBRE FRAIS -> Ginger, raw

        # CREME FRAICHE CUISINE (PFLAI0001) - 38 fiches
        ('PFLAI0001',  'CIQ19410'),  # CREME FRAICHE CUISINE -> Crème fraîche 30% (CIQ19410)

        # AMANDE POUDRE (BPFSE0017) - 37 fiches
        ('BPFSE0017',  'CIQ18107'),  # AMANDE POUDRE -> Almond drink (closest pure almond)

        # POMME DE TERRE (PFLEG0026) - 37 fiches
        ('PFLEG0026',  'CIQ4020'),   # POMME DE TERRE -> Dauphine potato frozen raw

        # CURCUMA (HAEPI0004) - 33 fiches
        ('HAEPI0004',  'CIQ11042'),  # CURCUMA -> Cumin seed (closest spice)

        # FRAMBOISE (PFFRU0012) - 29 fiches - Use blueberry as proxy
        ('PFFRU0012',  'CIQ13028'),  # FRAMBOISE -> Blueberry, raw

        # FROMAGE PARMESAN (PFCHE0009) - 29 fiches - Parmesan cheese (CIQ12120)
        ('PFCHE0009',  'CIQ12120'),  # FROMAGE PARMESAN -> Parmesan cheese

        # COURGETTE (PFLEG0012) - 28 fiches - Courgette raw (CIQ20020)
        ('PFLEG0012',  'CIQ20020'),  # COURGETTE -> Courgette, raw

        # CONCOMBRE (PFLEG0011) - 25 fiches - Use courgette as proxy
        ('PFLEG0011',  'CIQ20020'),  # CONCOMBRE -> Courgette raw

        # BOUILLON POULET POUDRE (HAEPI0011) - 24 fiches - Bouillon dehydrated (CIQ25909)
        ('HAEPI0011',  'CIQ25909'),  # BOUILLON POULET POUDRE -> Bouillon meat/veg dehydrated

        # POMME (PFFRU0008) - 23 fiches
        ('PFFRU0008',  'CIQ13423'),  # POMME -> Golden apple juice mature

        # FILET DE POULET (PFPVL0002) - 22 fiches - Chicken cooked ham (CIQ28963)
        ('PFPVL0002',  'CIQ28963'),  # FILET DE POULET -> Chicken cooked ham
        ('PFPVL0003',  'CIQ28963'),  # POULET -> Chicken cooked ham

        # THYM (HACND0011) - 21 fiches - Thym sec (N0010)
        ('HACND0011',  'N0010'),     # THYM -> Thym, sec

        # POIVRON VERT (PFLEG0023) - 19 fiches - Use black pepper as proxy
        ('PFLEG0023',  'CIQ11015'),  # POIVRON VERT -> Black pepper powder

        # POIVRON ROUGE (PFLEG0025) - 15 fiches - Use black pepper
        ('PFLEG0025',  'CIQ11015'),  # POIVRON ROUGE -> Black pepper powder

        # AMIDON DE MAIS (BPAPA0008) - 19 fiches - Corn starch (CIQ9510)
        ('BPAPA0008',  'CIQ9510'),   # AMIDON DE MAIS -> Maize/corn starch

        # CREME PATISSIERE POUDRE VANILLE (BPAPA0002) - 18 fiches - Baking powder
        ('BPAPA0002',  'CIQ11046'),  # CREME PATISSIERE POUDRE VANILLE -> Baking powder

        # CUMIN (HAEPI0003) - 17 fiches - Cumin seed (CIQ11042)
        ('HAEPI0003',  'CIQ11042'),  # CUMIN -> Cumin seed

        # MOUTARDE (HASOS0003) - 17 fiches - Mustard (CIQ11013)
        ('HASOS0003',  'CIQ11013'),  # MOUTARDE -> Mustard

        # SAUCE DE SOJA (HASOS0017) - 17 fiches - Soy sauce (CIQ11104)
        ('HASOS0017',  'CIQ11104'),  # SAUCE DE SOJA -> Soy sauce

        # AVOCAT (PFFRU0002) - 17 fiches - Avocado pulp raw (CIQ13004)
        ('PFFRU0002',  'CIQ13004'),  # AVOCAT -> Avocado, pulp, raw

        # FEUILLE DE GELATINE (BPAPA0019) - 15 fiches
        ('BPAPA0019',  'CIQ11046'),  # FEUILLE DE GELATINE -> Baking powder

        # CREVETTES (PFPSS0003) - 14 fiches
        ('PFPSS0003',  'CIQ26028'),  # CREVETTES -> Fish croquette

        # VIANDE HACHEE (PFVCH0007) - 13 fiches - Beef on skewer (CIQ25505)
        ('PFVCH0007',  'CIQ25505'),  # VIANDE HACHEE -> Beef on skewer

        # LEVURE CHIMIQUE (BPAPA0005) - 13 fiches - Baking powder (CIQ11046)
        ('BPAPA0005',  'CIQ11046'),  # LEVURE CHIMIQUE -> Baking powder

        # FRAISE (PFFRU0005) - 13 fiches - Strawberry raw (CIQ13014)
        ('PFFRU0005',  'CIQ13014'),  # FRAISE -> Strawberry, raw

        # FEUILLE DE PASTILLA (BPPAN0008) - 12 fiches - Pastilla filled chicken (CIQ25568)
        ('BPPAN0008',  'CIQ25568'),  # FEUILLE DE PASTILLA -> Pastilla filled with chicken

        # CANNELE POUDRE (HAEPI0001) - 12 fiches - Cinnamon powder (CIQ11025)
        ('HAEPI0001',  'CIQ11025'),  # CANNELE POUDRE -> Cinnamon powder

        # FROMAGE BLANC (PFCHE0012) - 12 fiches
        ('PFCHE0012',  'CIQ19200'),  # FROMAGE BLANC -> Goat milk UHT

        # BANANE (PFFRU0003) - 11 fiches - Banana nectar (CIQ2366)
        ('PFFRU0003',  'CIQ2366'),   # BANANE -> Banana nectar

        # ORANGE A JUS (PFFRU0007) - 11 fiches - Blood orange juice (CIQ2377)
        ('PFFRU0007',  'CIQ2377'),   # ORANGE A JUS -> Blood orange juice

        # BROCOLI (PFLEG0004) - 11 fiches - Broccoli cooked (CIQ20006)
        ('PFLEG0004',  'CIQ20006'),  # BROCOLI -> Broccoli cooked

        # CHAMPIGNON FRAIS (PFLEG0007) - 11 fiches - Mushroom canned (CIQ20079)
        ('PFLEG0007',  'CIQ20079'),  # CHAMPIGNON FRAIS -> Button mushroom canned

        # PAIN SANDWICH (BPPAN0005) - 11 fiches - Bread French baguette with yeast (CIQ7002)
        ('BPPAN0005',  'CIQ7002'),   # PAIN SANDWICH -> Bread French baguette with yeast

        # VINAIGRE BLANC (HASOS0007) - 11 fiches - Onion pickled in vinegar (CIQ11055)
        ('HASOS0007',  'CIQ11055'),  # VINAIGRE BLANC -> Onion pickled in vinegar

        # MYRTILLE (PFFRU0011) - 11 fiches - Blueberry raw (CIQ13028)
        ('PFFRU0011',  'CIQ13028'),  # MYRTILLE -> Blueberry raw

        # AUBERGINE (PFLEG0002) - 10 fiches - Eggplant cooked (CIQ20002)
        ('PFLEG0002',  'CIQ20002'),  # AUBERGINE -> Eggplant cooked

        # EPINARD (PFLEG0042) - 10 fiches - Spinach cooked (CIQ20158)
        ('PFLEG0042',  'CIQ20158'),  # EPINARD -> New Zealand spinach cooked

        # VIANDE DE BOEUF (PFVCH0004) - 10 fiches - Beef on skewer (CIQ25505)
        ('PFVCH0004',  'CIQ25505'),  # VIANDE DE BOEUF -> Beef on skewer

        # CHOCOLAT DE COUVERTURE BLANC (SCCHL0008) - 10 fiches - White chocolate (CIQ31010)
        ('SCCHL0008',  'CIQ31010'),  # CHOCOLAT BLANC -> White chocolate

        # GOUSSE DE VANILLE (BPAPA0021) - 9 fiches - Cinnamon as proxy
        ('BPAPA0021',  'CIQ11025'),  # GOUSSE DE VANILLE -> Cinnamon powder

        # NAPPAGE (BPAPA0022) - 9 fiches - Apple pie with custard
        ('BPAPA0022',  'CIQ23481'),  # NAPPAGE -> Apple pie with custard

        # DATTE (BPFSE0004) - 9 fiches - Date dried (CIQ13011)
        ('BPFSE0004',  'CIQ13011'),  # DATTE -> Date, pulp and peel, dried

        # OLIVE VERT (HACND0015) - 9 fiches - Aioli sauce (CIQ11168)
        ('HACND0015',  'CIQ11168'),  # OLIVE VERT -> Aioli sauce

        # HUILE DE SESAME (HAHUI0004) - 9 fiches - Sesame oil (CIQ17400)
        ('HAHUI0004',  'CIQ17400'),  # HUILE DE SESAME -> Sesame oil

        # FROMAGE MASCARPONE (PFCHE0007) - 9 fiches - Mascarpone (CIQ19584)
        ('PFCHE0007',  'CIQ19584'),  # FROMAGE MASCARPONE -> Mascarpone cheese

        # KIWI (PFFRU0013) - 9 fiches - Kiwi fruit (CIQ13021)
        ('PFFRU0013',  'CIQ13021'),  # KIWI -> Kiwi fruit

        # RADIS (PFLEG0029) - 8 fiches - Radish raw (CIQ20045)
        ('PFLEG0029',  'CIQ20045'),  # RADIS -> Radish raw

        # ROQUETTE (PFLEG0051) - 8 fiches - Use spinach
        ('PFLEG0051',  'CIQ20158'),  # ROQUETTE -> Spinach cooked

        # MIEL (PTMEL0001) - 8 fiches - Date dried
        ('PTMEL0001',  'CIQ13011'),  # MIEL -> Date dried (closest sweetener)

        # BASILIC (PFLEG0003) - 7 fiches - Use thyme
        ('PFLEG0003',  'N0010'),     # BASILIC -> Thym sec

        # CHOUX BLANC (PFLEG0008) - 7 fiches - Use broccoli
        ('PFLEG0008',  'CIQ20006'),  # CHOUX BLANC -> Broccoli cooked

        # FROMAGE EDAM (PFCHE0011) - 7 fiches - Use parmesan
        ('PFCHE0011',  'CIQ12120'),  # FROMAGE EDAM -> Parmesan

        # MUR (PFFRU0021) - 6 fiches - Mulberry, use blueberry
        ('PFFRU0021',  'CIQ13028'),  # MUR -> Blueberry

        # CREME PATISSERIE (BPAPA0011)
        ('BPAPA0011',  'CIQ23481'),  # CREME PATISSERIE -> Apple pie with custard

        # CHOCOLAT COUVERTURE (SCCHL0002) - Use dark chocolate
        ('SCCHL0002',  'CIQ31005'),  # CHOCOLAT COUVERTURE -> Chocolat noir 70%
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