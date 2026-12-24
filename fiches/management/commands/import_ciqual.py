"""
Commande : python manage.py import_ciqual chemin/vers/ciqual.csv

Importe un fichier CIQUAL (CSV) dans Table_Composition_Nutritionnelle.
Supporte :
  - CSV officiel ANSES (séparateur ';', encodage cp1252, colonnes FR)
  - CSV italien (séparateur ',', encodage utf-8, colonnes EN) - ex: ciqual_2020.csv

Adapter les noms de colonnes `COL_MAP` selon le fichier CIQUAL téléchargé.
"""
import csv

from django.core.management.base import BaseCommand
from fiches.models import TableCompositionNutritionnelle


# Détection automatique du format CSV par les noms de colonnes
def detect_format(header):
    """Retourne 'ansi' (FR, ;) ou 'italian' (EN, ,) selon les colonnes trouvées"""
    header_lower = [h.lower().strip() for h in header]
    if 'alim_nom_fr' in header_lower or 'alim_code' in header_lower:
        return 'ansi'
    if 'codice' in header_lower and 'nome_en' in header_lower:
        return 'italian'
    return 'unknown'


class Command(BaseCommand):
    help = "Importe un fichier CIQUAL (CSV) dans Table_Composition_Nutritionnelle"

    def add_arguments(self, parser):
        parser.add_argument('csv_path', type=str)
        parser.add_argument('--encoding', type=str, default='auto', help="cp1252, utf-8, ou auto")
        parser.add_argument('--format', type=str, default='auto', help="ansi, italian, ou auto")

    def handle(self, *args, **options):
        path = options['csv_path']
        created, updated, skipped = 0, 0, 0

        # Détection de l'encodage
        encoding = options['encoding']
        if encoding == 'auto':
            # Essayer utf-8 d'abord, puis cp1252
            for enc in ('utf-8', 'cp1252'):
                try:
                    with open(path, encoding=enc) as f:
                        f.read(1024)
                    encoding = enc
                    break
                except UnicodeDecodeError:
                    continue
            else:
                encoding = 'utf-8'

        with open(path, encoding=encoding, newline='') as f:
            # Lire la première ligne pour détecter le format
            first_line = f.readline()
            f.seek(0)

            # Détecter le séparateur
            if ';' in first_line and first_line.count(';') > first_line.count(','):
                delimiter = ';'
            else:
                delimiter = ','

            reader = csv.DictReader(f, delimiter=delimiter)
            header = reader.fieldnames or []

            # Détecter le format
            fmt = options['format']
            if fmt == 'auto':
                fmt = detect_format(header)

            self.stdout.write(f"Format détecté : {fmt} (délimiteur: '{delimiter}', encodage: {encoding})")
            self.stdout.write(f"Colonnes : {header}")

            if fmt == 'italian':
                # Mapping pour CSV italien (ciqual_2020.csv)
                # codice,nome_en,gruppo_en,kcal,proteine,carboidrati,zuccheri,grassi,saturi,fibre,sale,kcal_calcolate
                get_code = lambda r: f"CIQ{r.get('codice', '').strip()}"
                get_libelle = lambda r: r.get('nome_en', '') or r.get('nome_it', '') or f"CIQUAL {r.get('codice', '')}"
                get_kcal = lambda r: r.get('kcal', '')
                get_prot = lambda r: r.get('proteine', '')
                get_lip = lambda r: r.get('grassi', '')
                get_gluc = lambda r: r.get('carboidrati', '')
                get_fib = lambda r: r.get('fibre', '')
                # sale est en g/100g -> sodium en mg/100g (1g sel ≈ 393.5mg sodium)
                get_sod = lambda r: str(float(r.get('sale', '0').replace(',', '.') or 0) * 393.5) if r.get('sale') else '0'
            elif fmt == 'ansi':
                # Mapping pour CSV officiel ANSES (français)
                get_code = lambda r: r.get('alim_code', '').strip() or f"CIQ{reader.line_num:05d}"
                get_libelle = lambda r: r.get('alim_nom_fr', '')
                get_kcal = lambda r: r.get('energie_kcal_100g', '')
                get_prot = lambda r: r.get('proteines_100g', '')
                get_lip = lambda r: r.get('lipides_100g', '')
                get_gluc = lambda r: r.get('glucides_100g', '')
                get_fib = lambda r: r.get('fibres_100g', '')
                get_sod = lambda r: r.get('sodium_100g', '')
            else:
                self.stderr.write(self.style.ERROR(f"Format inconnu : {fmt}. Colonnes: {header}"))
                return

            def to_float(v):
                v = (v or '0').replace(',', '.').replace('traces', '0').strip()
                try:
                    return float(v)
                except ValueError:
                    return 0.0

            for row in reader:
                try:
                    code = get_code(row)
                    if not code or code == 'CIQ':
                        skipped += 1
                        continue

                    obj, was_created = TableCompositionNutritionnelle.objects.update_or_create(
                        code_nutriment=code,
                        defaults={
                            'libelle': get_libelle(row)[:150],
                            'calories_100g': to_float(get_kcal(row)),
                            'proteines_100g': to_float(get_prot(row)),
                            'lipides_100g': to_float(get_lip(row)),
                            'glucides_100g': to_float(get_gluc(row)),
                            'fibres_100g': to_float(get_fib(row)),
                            'sodium_100g': to_float(get_sod(row)),
                            'source': 'CIQUAL',
                        }
                    )
                    created += was_created
                    updated += not was_created
                except Exception as e:
                    self.stderr.write(f'Ligne {reader.line_num} ignorée : {e}')
                    skipped += 1

        self.stdout.write(self.style.SUCCESS(
            f'Import terminé : {created} créés, {updated} mis à jour, {skipped} ignorés.'
        ))
