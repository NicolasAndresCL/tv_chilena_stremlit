import streamlit as st
from scraper import get_channels_data

# Configuración Pro
st.set_page_config(
    page_title="Chile TV Live Ops",
    page_icon="📺",
    layout="wide"
)

# CSS Customizado para un look moderno
st.markdown("""
    <style>
    .stApp { background-color: #0b0e14; }
    
    .channel-card {
        background-color: #1a1c23;
        border: 1px solid #2d2f39;
        border-radius: 12px;
        padding: 15px;
        text-align: center;
        transition: all 0.3s ease;
        min-height: 180px;
        display: flex;
        flex-direction: column;
        justify-content: center;
        align-items: center;
    }
    
    .channel-card:hover {
        border-color: #ff4b4b;
        box-shadow: 0px 0px 15px rgba(255, 75, 75, 0.3);
        transform: translateY(-3px);
    }
    
    .logo-img {
        max-height: 70px;
        max-width: 120px;
        margin-bottom: 12px;
        filter: drop-shadow(2px 4px 6px black);
    }
    
    .channel-title {
        color: #ffffff;
        font-size: 1rem;
        font-weight: 500;
        margin-bottom: 10px;
        font-family: 'Segoe UI', sans-serif;
    }
    
    /* Ocultar decoraciones de Streamlit */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    </style>
    """, unsafe_allow_html=True)

# --- HEADER ---
col_head1, col_head2 = st.columns([2, 1])
with col_head1:
    st.title("📺 TV Digital Chile")
    st.write("Interfaz optimizada libre de publicidad visual.")

# --- LÓGICA DE CARGA ---
@st.cache_data(ttl=3600)
def load_data():
    data = get_channels_data()
    # Eliminar duplicados por URL y ordenar alfabéticamente
    unique = {ch['url']: ch for ch in data}.values()
    return sorted(list(unique), key=lambda x: x['name'])

channels = load_data()

# --- BUSCADOR ---
with col_head2:
    search = st.text_input("🔍 Buscar canal...", placeholder="Ej: TVN, Mega...")

# Filtrar canales según búsqueda
if search:
    channels = [c for c in channels if search.lower() in c['name'].lower()]

# --- GRID DE CANALES ---
if not channels:
    st.warning("No se encontraron canales que coincidan con tu búsqueda.")
else:
    # 6 columnas para aprovechar el ancho de pantalla
    cols = st.columns(6)
    
    for idx, ch in enumerate(channels):
        with cols[idx % 6]:
            # Contenedor Visual
            st.markdown(f"""
                <div class="channel-card">
                    <img src="{ch['logo']}" class="logo-img">
                    <div class="channel-title">{ch['name']}</div>
                </div>
            """, unsafe_allow_html=True)
            
            # Botón de acción
            st.link_button("Sintonizar", ch['url'], use_container_width=True)

st.divider()
st.caption(f"Status: Online | {len(channels)} señales detectadas | Ubicación: Chile")