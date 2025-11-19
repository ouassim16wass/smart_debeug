import streamlit as st
from pathlib import Path
from app.core.config import load_config
from app.core.runner import run_script
from app.core.ai_client import query_ai
from app.core.validator import validate_json
from app.core.patcher import apply_patches

def run_interface():
    cfg = load_config()

    st.title("🧠 IA Fix Tool — Debugger Automatique")

    project = Path(cfg["project_path"])
    venv = project / cfg["venv_name"] / "Scripts" / "python.exe"
    script = project / cfg["script_to_run"]

    st.write(f"Projet : `{project}`")
    st.write(f"Script : `{script.name}`")

    if st.button("Analyser et Corriger"):
        code = script.read_text()
        stdout, stderr = run_script(venv, str(script))

        st.subheader("📤 Sortie du script")
        st.code(stdout)

        st.subheader("❌ Traceback")
        st.code(stderr)

        if not stderr:
            st.success("Aucune erreur détectée.")
            return

        raw = query_ai(code, stderr)
        st.subheader("📥 JSON renvoyé par l’IA")
        st.code(raw)

        try:
            data = validate_json(raw)
        except Exception as e:
            st.error(f"Erreur JSON : {e}")
            return

        if not data["fixable"]:
            st.error(f"Erreur non fixable : {data['reason']}")
            return

        if st.button("✔ Appliquer les correctifs"):
            apply_patches(script, data["patches"])
            st.success("Correctifs appliqués !")
