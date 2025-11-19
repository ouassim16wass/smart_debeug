from pathlib import Path
from dotenv import load_dotenv

from app.core.runner import run_script, find_venv_python
from app.core.ai_client import query_ai
from app.core.validator import validate_json
from app.core.patcher import apply_patches

load_dotenv()

def main():
    script_path = Path("script.py")  # si tu veux utiliser un script par défaut
    project = script_path.parent

    python_bin = find_venv_python(project)

    if python_bin is None:
        print("❌ Aucun venv détecté.")
        python_bin = input("➡ Entrez le chemin du python.exe du venv à utiliser : ")

    print(f"\n➡ Interpréteur utilisé : {python_bin}")

    code = script_path.read_text()
    stdout, stderr = run_script(python_bin, str(script_path))

    print("\n=== TRACEBACK ===")
    print(stderr)

    if not stderr:
        print("\nAucune erreur détectée.")
        return

    raw_json = query_ai(code, stderr)
    data = validate_json(raw_json)

    print("\n📘 Explication pédagogique :")
    print(data["explanation"])

    print("\n🛠 Correctifs proposés :")
    for p in data["patches"]:
        print(f"➡ lignes {p['start_line']} → {p['end_line']}")

    confirm = input("\nAppliquer les correctifs ? (o/n) : ").strip().lower()
    if confirm in ["o", "y", "yes", "oui"]:
        apply_patches(script_path, data["patches"])
        print("\n✔ Correctifs appliqués !")
    else:
        print("\n❌ Correction annulée.")

if __name__ == "__main__":
    main()
