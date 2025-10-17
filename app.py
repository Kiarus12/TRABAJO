# app.py
"""
Streamlit app: Datos generales — Elecciones Generales Perú 2026
Incluye hechos verificados y enlaces a las fuentes oficiales.
"""

import streamlit as st
import json
from datetime import date

# --- Metadatos y datos verificables (actualizar si ONPE/JNE/RENIEC publican cambios) ---
ELECTION_DATA = {
    "proceso": "Elecciones Generales 2026 (Perú)",
    "fecha_primera_vuelta": "2026-04-12",
    "horario_votacion": "07:00 - 17:00",
    "decreto_convocatoria": "D.S. N.º 039-2025-PCM",
    "autoridad_organizadora": "ONPE (Oficina Nacional de Procesos Electorales)",
    "que_se_elige": [
        "Presidente de la República (y 2 vicepresidentes)",
        "Congreso de la República (nuevo diseño bicameral: Senado y Cámara de Diputados)",
        "Representantes al Parlamento Andino"
    ],
    "cierre_padron_electoral": "2025-10-14",
    "fuentes": {
        "onpe_portal_electoral": "https://eg2026.onpe.gob.pe/",
        "decreto_039_2025_pcm": "https://www.gob.pe/institucion/pcm/normas-legales/6709184-039-2025-pcm",
        "onpe_campanas": "https://www.gob.pe/institucion/onpe/campanas/104066-elecciones-generales-2026",
        "reniec_padron": "https://www.gob.pe/institucion/reniec/noticias/1260772-en-seis-dias-se-cierra-el-padron-electoral",
        "jne_cronograma_pdf": "https://portal.jne.gob.pe/portal_documentos/files/6870074e-526d-4cea-a9de-110a464de7a3.pdf"
    },
    "generado_en": str(date.today())
}

# --- STREAMLIT UI ---
st.set_page_config(page_title="Datos Elecciones Perú 2026", layout="wide")

st.title("📊 Datos generales — Elecciones Generales Perú 2026 (lista para GitHub)")
st.markdown(
    "Este pequeño dashboard contiene **hechos verificables** sobre las Elecciones Generales 2026 en Perú. "
    "Los datos mostrados provienen de ONPE, PCM, RENIEC y JNE (enlaces en la sección de fuentes)."
)

st.header("Resumen rápido")
col1, col2 = st.columns([2, 3])

with col1:
    st.subheader("Fecha y horario")
    st.write("**Primera vuelta:**", ELECTION_DATA["fecha_primera_vuelta"])
    st.write("**Horario de votación:**", ELECTION_DATA["horario_votacion"])
    st.write("**Cierre padrón electoral:**", ELECTION_DATA["cierre_padron_electoral"])

with col2:
    st.subheader("Qué se elige")
    st.write("\n".join(f"- {item}" for item in ELECTION_DATA["que_se_elige"]))
    st.write("**Decreto de convocatoria:**", ELECTION_DATA["decreto_convocatoria"])
    st.write("**Autoridad organizadora:**", ELECTION_DATA["autoridad_organizadora"])

st.header("Fuentes oficiales (abre en nueva pestaña)")
for name, url in ELECTION_DATA["fuentes"].items():
    st.markdown(f"- [{name}]({url})")

st.header("JSON con los datos (útil para tu repo o backend)")
st.code(json.dumps(ELECTION_DATA, indent=2, ensure_ascii=False), language="json")

# Botón para descargar README.md listo para pegar en GitHub
README_MD = f"""# Datos generales — Elecciones Generales Perú 2026

**Fuente de estos datos:** ONPE / PCM / RENIEC / JNE (links abajo).

- **Proceso:** Elecciones Generales 2026 (Perú)
- **Primera vuelta:** {ELECTION_DATA['fecha_primera_vuelta']}
- **Horario de votación:** {ELECTION_DATA['horario_votacion']}
- **Cierre del padrón electoral:** {ELECTION_DATA['cierre_padron_electoral']}
- **Decreto de convocatoria:** {ELECTION_DATA['decreto_convocatoria']}
- **Qué se elige:**
  - {ELECTION_DATA['que_se_elige'][0]}
  - {ELECTION_DATA['que_se_elige'][1]}
  - {ELECTION_DATA['que_se_elige'][2]}

## Fuentes
- ONPE — Portal informativo: {ELECTION_DATA['fuentes']['onpe_portal_electoral']}
- Decreto Supremo N.º 039-2025-PCM: {ELECTION_DATA['fuentes']['decreto_039_2025_pcm']}
- ONPE (campañas): {ELECTION_DATA['fuentes']['onpe_campanas']}
- RENIEC (cierre padrón): {ELECTION_DATA['fuentes']['reniec_padron']}
- JNE (cronograma): {ELECTION_DATA['fuentes']['jne_cronograma_pdf']}

> Nota: Si las autoridades electorales publican cambios, actualiza este README con las nuevas fechas/entradas.
"""

st.download_button(
    label="📥 Descargar README.md",
    data=README_MD,
    file_name="README_elej_2026_PERU.md",
    mime="text/markdown"
)

st.caption("Hechos verificados: ONPE, PCM, RENIEC y JNE. Mantén las fuentes actualizadas si hay cambios oficiales.")
