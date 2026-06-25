import hashlib
import random
from dataclasses import dataclass
from io import BytesIO

import streamlit as st
from PIL import Image, ImageStat, ImageOps

st.set_page_config(page_title="Detector de Pucios", page_icon="🟢", layout="centered")

PUCIOS = [
    {
        "tipo": "Prepucio",
        "rareza": "Común",
        "clasificacion": "Pucius Anticipatus",
        "habitat": "Antes de que pase algo importante",
        "poder": "Genera expectativa incómoda",
        "descripcion": "Un pucio en fase previa. Todavía no se manifiesta completamente, pero ya se siente en el ambiente.",
    },
    {
        "tipo": "Postpucio",
        "rareza": "Común",
        "clasificacion": "Pucius Consequentia",
        "habitat": "Después de reuniones, asados y decisiones dudosas",
        "poder": "Deja consecuencias inexplicables",
        "descripcion": "Aparece cuando el pucio original ya ocurrió, pero su energía residual sigue alterando la realidad.",
    },
    {
        "tipo": "Metapucio",
        "rareza": "Raro",
        "clasificacion": "Pucius Reflexivus",
        "habitat": "Sillas, oficinas, departamentos y conversaciones profundas",
        "poder": "Hace que el pucio piense en sí mismo",
        "descripcion": "Estado avanzado donde el pucio adquiere conciencia de su propia condición pucial.",
    },
    {
        "tipo": "Underpucio",
        "rareza": "Raro",
        "clasificacion": "Pucius Subterraneus",
        "habitat": "Debajo de mesas, apps beta y grupos de WhatsApp",
        "poder": "Opera desde las sombras",
        "descripcion": "No siempre se ve, pero está ahí. Todo underpucio deja señales indirectas de actividad pucial.",
    },
    {
        "tipo": "Hiperpucio",
        "rareza": "Épico",
        "clasificacion": "Pucius Exageratus",
        "habitat": "Objetos demasiado intensos para su propósito",
        "poder": "Amplifica cualquier situación al 300%",
        "descripcion": "Pucio llevado al extremo. No entra a una pieza: irrumpe filosóficamente.",
    },
    {
        "tipo": "Criptopucio",
        "rareza": "Legendario",
        "clasificacion": "Pucius Occultus",
        "habitat": "Fotos borrosas, esquinas oscuras y teorías no verificadas",
        "poder": "Solo existe cuando nadie lo puede probar",
        "descripcion": "Entidad altamente especulativa. Algunos dicen haberlo visto; otros dicen que el verlo lo destruye.",
    },
    {
        "tipo": "Parapucio",
        "rareza": "Inusual",
        "clasificacion": "Pucius Lateralus",
        "habitat": "Al lado de otros pucios más famosos",
        "poder": "Acompañamiento pucial silencioso",
        "descripcion": "No protagoniza, pero altera el contexto. Sin parapucio, el pucio principal pierde estabilidad narrativa.",
    },
    {
        "tipo": "Cuantopucio",
        "rareza": "Mítico",
        "clasificacion": "Pucius Probabilisticus",
        "habitat": "Cámaras, sensores y laboratorios inventados",
        "poder": "Existe y no existe hasta ser observado",
        "descripcion": "Mientras no lo analices, puede ser cualquier pucio. Al tomar la foto, colapsa en una categoría específica.",
    },
]


def image_signature(image: Image.Image) -> int:
    """Creates a deterministic seed from the image content."""
    small = ImageOps.exif_transpose(image).convert("RGB").resize((64, 64))
    buffer = BytesIO()
    small.save(buffer, format="PNG")
    digest = hashlib.sha256(buffer.getvalue()).hexdigest()
    return int(digest[:12], 16)


def analyze_pucio(image: Image.Image) -> dict:
    seed = image_signature(image)
    rng = random.Random(seed)

    img = ImageOps.exif_transpose(image).convert("RGB").resize((128, 128))
    stat = ImageStat.Stat(img)
    brightness = sum(stat.mean) / 3
    contrast = sum(stat.stddev) / 3

    # Fake-scientific scoring: deterministic, image-dependent, and funny.
    pucialidad = int(max(12, min(99, (brightness * 0.27 + contrast * 0.91 + rng.randint(0, 38)))))
    metaprob = int(max(1, min(99, (contrast * 1.15 + rng.randint(0, 45)))))

    idx = (seed + int(brightness) + int(contrast)) % len(PUCIOS)
    pucio = PUCIOS[idx].copy()
    pucio["pucialidad"] = pucialidad
    pucio["probabilidad_meta"] = metaprob
    pucio["codigo"] = f"PUC-{seed % 9999:04d}"
    return pucio


def badge_color(rareza: str) -> str:
    return {
        "Común": "#64ff7a",
        "Inusual": "#7ad7ff",
        "Raro": "#a879ff",
        "Épico": "#ffb84d",
        "Legendario": "#ff5edb",
        "Mítico": "#ffffff",
    }.get(rareza, "#64ff7a")


st.markdown(
    """
    <style>
    .main {background: radial-gradient(circle at top, #12172b 0, #050713 45%, #03040a 100%);}
    .stApp {background: radial-gradient(circle at top, #12172b 0, #050713 45%, #03040a 100%); color: #f4f4ff;}
    .pucio-card {border: 1px solid rgba(139, 92, 246, .6); border-radius: 20px; padding: 20px; background: rgba(12, 16, 34, .86); box-shadow: 0 0 22px rgba(87, 255, 111, .12);}
    .metric {font-size: 48px; font-weight: 800; color: #64ff7a; margin: 0;}
    .label {font-size: 13px; color: #a879ff; text-transform: uppercase; letter-spacing: .08em; margin-bottom: 0;}
    .small {color: #cfd2ff;}
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("🟢 Detector de Pucios")
st.caption("La realidad está llena de pucio. Nosotros te ayudamos a verlo.")

mode = st.radio("Método de captura", ["Cámara", "Subir imagen"], horizontal=True)

image_file = None
if mode == "Cámara":
    image_file = st.camera_input("Apunta a un objeto sospechosamente pucial")
else:
    image_file = st.file_uploader("Sube una foto para analizar", type=["jpg", "jpeg", "png", "webp"])

if image_file is None:
    st.info("Toma o sube una foto para iniciar el análisis pucial.")
    st.stop()

image = Image.open(image_file)
st.image(image, caption="Objeto bajo investigación pucial", use_container_width=True)

with st.spinner("Analizando partículas puciales... calibrando metapucio..."):
    result = analyze_pucio(image)

color = badge_color(result["rareza"])

st.markdown("---")
st.subheader("Resultado del análisis")

st.markdown(
    f"""
    <div class="pucio-card">
        <p class="label">Tipo de pucio detectado</p>
        <h1 style="margin-top:0; color:{color};">{result['tipo']}</h1>
        <p class="small"><b>Código:</b> {result['codigo']}</p>
        <p class="small"><b>Clasificación:</b> {result['clasificacion']}</p>
        <p class="small"><b>Rareza:</b> {result['rareza']}</p>
        <p class="small"><b>Hábitat:</b> {result['habitat']}</p>
        <p class="small"><b>Poder pucial:</b> {result['poder']}</p>
        <p style="font-size:18px;">“{result['descripcion']}”</p>
    </div>
    """,
    unsafe_allow_html=True,
)

col1, col2 = st.columns(2)
with col1:
    st.markdown('<p class="label">Nivel de pucialidad</p>', unsafe_allow_html=True)
    st.markdown(f'<p class="metric">{result["pucialidad"]}%</p>', unsafe_allow_html=True)
    st.progress(result["pucialidad"] / 100)
with col2:
    st.markdown('<p class="label">Probabilidad de metapucio</p>', unsafe_allow_html=True)
    st.markdown(f'<p class="metric">{result["probabilidad_meta"]}%</p>', unsafe_allow_html=True)
    st.progress(result["probabilidad_meta"] / 100)

st.markdown("---")
st.caption("Advertencia: este detector no tiene validez científica, salvo en reuniones donde todos estén de acuerdo en que sí.")
