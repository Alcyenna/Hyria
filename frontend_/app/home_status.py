import os, requests, streamlit as st

BACKEND_API = os.getenv("BACKEND_URL", "http://backend:8000")          # utilisé par le conteneur
BACKEND_PUBLIC = os.getenv("BACKEND_PUBLIC_URL", "http://localhost:8000")  # visible depuis le navigateur hôte

st.title("Hyria • Accueil")
st.write("Frontend ✅")

with st.status("Vérification du backend...", expanded=True):
    try:
        r = requests.get(f"{BACKEND_API}/health", timeout=5)
        st.write(f"GET {BACKEND_API}/health → {r.status_code}")
        st.success("Backend ✅" if r.ok else "Backend ❌")
    except Exception as e:
        st.error(f"Backend ❌  ({e})")

st.link_button("👉 Ouvrir l'API (Swagger /docs)", f"{BACKEND_PUBLIC}/docs")
