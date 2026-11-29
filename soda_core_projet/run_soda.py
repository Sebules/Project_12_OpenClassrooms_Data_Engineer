
import subprocess
from pathlib import Path
from datetime import datetime

# Répertoire du projet
PROJECT_DIR = Path(__file__).resolve().parent

# Fichier de sortie
REPORT_DIR = PROJECT_DIR / "reports"
REPORT_DIR.mkdir(exist_ok=True)

# Nom du rapport avec date et heure
timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
report_file = REPORT_DIR / f"soda_scan_{timestamp}.txt"

print("Lancement du scan Soda dans Docker Compose...")

# Exécution de Soda
result = subprocess.run(
    ["docker", "compose", "run", "--rm", "soda"],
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
