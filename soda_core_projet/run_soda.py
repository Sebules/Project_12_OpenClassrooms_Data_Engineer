
import subprocess
from pathlib import Path
from datetime import datetime
import os

# Répertoire du projet
PROJECT_DIR = Path(__file__).resolve().parent

DATA_SOURCE = os.getenv("SODA_DATA_SOURCE", "my_postgres")
CONFIG_FILE = PROJECT_DIR / os.getenv("SODA_CONFIG", "configuration.yml")
CHECKS_FILE = PROJECT_DIR / os.getenv("SODA_CHECKS", "checks.yml")

# Fichier de sortie
REPORT_DIR = PROJECT_DIR / "reports"
REPORT_DIR.mkdir(exist_ok=True)

# Nom du rapport avec date et heure
timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
report_file = REPORT_DIR / f"soda_scan_{timestamp}.txt"

for path in (CONFIG_FILE, CHECKS_FILE):
    if not path.exists():
        raise FileNotFoundError(f"Fichier Soda introuvable : {path}")

command = [
    "soda", "scan",
    "-d", DATA_SOURCE,
    "-c", str(CONFIG_FILE),
    str(CHECKS_FILE),
    "-V",
]
print("Lancement du scan Soda...")
print("Commande :", " ".join(command))

# Exécution de Soda
result = subprocess.run(
    command,
    cwd=PROJECT_DIR,
    capture_output=True,
    text=True,
    encoding="utf-8",
    errors="replace"
)

# Récupération des résultats
output = result.stdout
errors = result.stderr

# Création du rapport
with open(report_file, "w", encoding="utf-8") as file:
    file.write("====================================\n")
    file.write("       RAPPORT SODA CORE\n")
    file.write("====================================\n")
    file.write(f"Date : {datetime.now()}\n")
    file.write(f"Code retour : {result.returncode}\n\n")

    file.write("========== RESULTATS DU SCAN ==========\n")
    file.write(output)

    file.write("\n========== ERREURS ==========\n")
    file.write(errors)

    if result.returncode == 0:
        file.write("\nSTATUT FINAL : SUCCES\n")
    else:
        file.write("\nSTATUT FINAL : ECHEC\n")

print(f"Rapport enregistré : {report_file}")

# Affichage dans le terminal
print(output)

if errors:
    print(errors)

if result.returncode != 0:
    raise RuntimeError("Le scan Soda a échoué.")
else:
    print("Scan Soda terminé avec succès.")