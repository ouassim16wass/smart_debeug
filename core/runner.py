import subprocess
from pathlib import Path

def find_venv_python(project_path):
    """
    Trouve automatiquement un python.exe dans un venv du projet cible.
    Cherche : .venv, venv, env
    """
    project = Path(project_path)

    candidates = [".venv", "venv", "env"]

    for c in candidates:
        candidate = project / c / "Scripts" / "python.exe"
        if candidate.exists():
            return str(candidate)

    return None


def run_script(venv_python, script_path):
    """
    Exécute le script *dans le venv du projet*, capture stdout + stderr (traceback).
    """
    result = subprocess.run(
        [venv_python, script_path],
        capture_output=True,
        text=True
    )

    stdout = result.stdout.strip()
    stderr = result.stderr.strip()

    return stdout, stderr
