"""
Script de test de connexion SQL Server pour le projet nutrition-app.
Lance avec : python test_connexion.py
"""
import os
from pathlib import Path

# Lecture simple du .env (sans python-decouple pour éviter les dépendances)
def lire_env():
    env_path = Path(__file__).parent / ".env"
    valeurs = {}
    if env_path.exists():
        for ligne in env_path.read_text(encoding="utf-8").splitlines():
            ligne = ligne.strip()
            if not ligne or ligne.startswith("#") or "=" not in ligne:
                continue
            key, val = ligne.split("=", 1)
            valeurs[key.strip()] = val.strip()
    return valeurs

env = lire_env()

print("=" * 60)
print("TEST DE CONNEXION SQL SERVER")
print("=" * 60)
print(f"Base      : {env.get('DB_NAME', 'GClinique_MarocOLIV')}")
print(f"Serveur   : {env.get('DB_HOST', 'localhost')}")
print(f"Port      : {env.get('DB_PORT', '1433')}")
print(f"Utilisateur: {env.get('DB_USER', 'app_fiches')}")
print(f"Driver    : {env.get('DB_DRIVER', 'ODBC Driver 17 for SQL Server')}")
print("=" * 60)

# Test 1 : connexion directe avec pyodbc
try:
    import pyodbc
    print("\n[1] Test pyodbc ...", end=" ")
    cnxn = pyodbc.connect(
        driver=env.get('DB_DRIVER', 'ODBC Driver 17 for SQL Server'),
        server=f"{env.get('DB_HOST', 'localhost')},{env.get('DB_PORT', '1433')}",
        database=env.get('DB_NAME', 'GClinique_MarocOLIV'),
        uid=env.get('DB_USER', 'app_fiches'),
        pwd=env.get('DB_PASSWORD', ''),
        TrustServerCertificate='yes',
        timeout=10,
    )
    cursor = cnxn.cursor()
    cursor.execute("SELECT DB_NAME() AS dbname, @@VERSION AS version")
    row = cursor.fetchone()
    print("OK")
    print(f"     Connecté à la base : {row.dbname}")
    print(f"     Version SQL Server : {row.version[:60]}...")
    cnxn.close()
except ImportError:
    print("\n[1] pyodbc non installé. Installe avec : pip install pyodbc")
except Exception as e:
    print(f"\n[1] ÉCHEC pyodbc : {e}")

# Test 2 : connexion via Django ORM
try:
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
    import django
    django.setup()
    from django.db import connection
    print("\n[2] Test Django ORM ...", end=" ")
    with connection.cursor() as cursor:
        cursor.execute("SELECT TOP 1 Code, Designation FROM dbo.Fiche_technique")
        row = cursor.fetchone()
    print("OK")
    if row:
        print(f"     Première fiche trouvée : Code={row[0]}, Designation={row[1]}")
    else:
        print("     Aucune fiche dans la table Fiche_technique (base vide ou table absente).")
except Exception as e:
    print(f"\n[2] ÉCHEC Django ORM : {e}")

print("\n" + "=" * 60)
