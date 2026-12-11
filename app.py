import streamlit as st

st.set_page_config(
    page_title="Panel de Control Meteorológico y Climático",
    page_icon="📊",
    layout="wide"
)

# =====================================================================
# ZONA DE CONFIGURACIÓN: AÑADE O EDITA TUS ENLACES AQUÍ
# Usa seccion="atmos" para Dinámica Atmosférica
# Usa seccion="cca" para Monitorización CCA
# =====================================================================
HERRAMIENTAS = [
    # --- DINÁMICA ATMOSFÉRICA ---
    {
        "seccion": "atmos",
        "titulo": "Estado del Vórtice Polar",
        "descripcion": "Monitoreo del SPV, viento zonal a 10 hPa y predicciones de SSW.",
        "fuente": "Weatheriscool",
        "url": "https://" + "weatheriscool.com"
    },
    {
        "seccion": "atmos",
        "titulo": "Masas de Aire (HYSPLIT)",
        "descripcion": "Modelos de trayectorias híbridas lagrangianas de partículas monocapa.",
        "fuente": "NOAA",
        "url": "https://" + "www.ready.noaa.gov" + "/hypub-bin/trajtype.pl"
    },
    {
        "seccion": "atmos",
        "titulo": "Vorticidad Potencial",
        "descripcion": "Análisis dinámico global a 200 hPa basado en el ensamble GFS.",
        "fuente": "Tropical Tidbits",
        "url": "https://" + "https://tropicaltidbits.com" + "/analysis/models/?model=gfs-ens&region=global&pkg=chi200Mean"
    },
    {
        "seccion": "atmos",
        "titulo": "Diagrama MJO (GEFS)",
        "descripcion": "Predicción de la Oscilación Madden-Julian por el modelo americano.",
        "fuente": "CPC / NOAA",
        "url": "https://" + "www.cpc.ncep.noaa.gov" + "/products/precip/CWlink/MJO/foregfs.shtml"
    },
    {
        "seccion": "atmos",
        "titulo": "Diagrama MJO (ECMWF)",
        "descripcion": "Evolución del índice de la Oscilación Madden-Julian según el modelo europeo.",
        "fuente": "ECMWF",
        "url": "https://" + "charts.ecmwf.int" + "/products/mofc_multi_mjo_family_index"
    },
    {
        "seccion": "atmos",
        "titulo": "AAM and GWO Forecast",
        "descripcion": "Momento Angular Atmosférico y previsión del Global Wind Oscillation.",
        "fuente": "NIU Atlas",
        "url": "https://" + "atlas.niu.edu" + "/gwo/"
    },
    {
        "seccion": "atmos",
        "titulo": "Diagrama BSISO 1-2",
        "descripcion": "Monitoreo de la Oscilación Boreal del Verano Intraestacional.",
        "fuente": "APCC",
        "url": "https://" + "www.apcc21.org" + "/prediction/bsiso/moni?lang=en"
    },

    # --- MONITORIZACIÓN CCA ---
    {
        "seccion": "cca",
        "titulo": "EuroMed Records",
        "descripcion": "Seguimiento y registro de efemérides y récords meteorológicos en Europa y el Mediterráneo.",
        "fuente": "BullasWeather",
        "url": "https://" + "https://bullasmeteo.com" + "/europe-records-test/"
    },
    {
        "seccion": "cca",
        "titulo": "Global Climate Change Visuals",
        "descripcion": "Indicadores globales de cambio climático, anomalías térmicas, hielo marino y reanálisis ERA5.",
        "fuente": "Zachary Labe",
        "url": "https://" + "zacklabe.com" + "/climate-change-indicators/"
    },
    {
        "seccion": "cca",
        "titulo": "AEMET Spain Station Climate",
        "descripcion": "Explorador climático interactivo, anomalías diarias/mensuales y seguimiento de olas de calor y frío en España.",
        "fuente": "BullasMeteo",
        "url": "https://" + "bullasmeteo.com" + "/openmeteo_test/latest_aemet_spain_station_climate.html"
    }
]

# =====================================================================
# ESTILOS CSS PERSONALIZADOS
# =====================================================================
st.markdown("""
<style>
    .stApp {
        background-color: #0b1120;
        color: #f8fafc;
    }
    .meteo-card {
        background-color: #1e293b;
        border: 1px solid #334155;
        border-radius: 12px;
        padding: 1.3rem;
        margin-bottom: 1rem;
        display: flex;
        flex-direction: column;
        justify-content: space-between;
        min-height: 185px;
        text-decoration: none !important;
        transition: transform 0.2s ease, border-color 0.2s ease, background-color 0.2s ease;
    }
    .meteo-card:hover {
        transform: translateY(-4px);
        background-color: #273549;
    }
    .card-atmos:hover { border-color: #38bdf8; }
    .card-cca:hover { border-color: #fb923c; }

    .card-header {
        display: flex;
        justify-content: space-between;
        align-items: flex-start;
        margin-bottom: 0.5rem;
    }
    .card-title {
        color: #f8fafc;
        font-size: 1.1rem;
        font-weight: 700;
        margin: 0;
    }
    .card-desc {
        color: #94a3b8;
        font-size: 0.9rem;
        line-height: 1.4;
        margin-bottom: 1rem;
    }
    .card-footer {
        display: flex;
        justify-content: space-between;
        align-items: center;
        border-top: 1px solid rgba(255, 255, 255, 0.08);
        padding-top: 0.75rem;
        font-size: 0.8rem;
        font-weight: 600;
    }
    .tag-atmos { color: #38bdf8; }
    .tag-cca { color: #fb923c; }
    .open-hint { color: #94a3b8; font-size: 0.75rem; }
</style>
""", unsafe_allow_html=True)

# =====================================================================
# INTERFAZ PRINCIPAL
# =====================================================================
st.title("📊 Panel de Control Meteorológico")
st.caption("Acceso rápido a herramientas dinámicas, teleconexiones y monitorización climática")

col_search, col_filter = st.columns([2, 2])
with col_search:
    busqueda = st.text_input("🔍 Buscar herramienta o fuente", placeholder="Ej. Vórtice, MJO, BullasMeteo, ERA5...")
with col_filter:
    filtro = st.radio(
        "Mostrar sección",
        ["Todas", "Dinámica Atmosférica", "Monitorización CCA"],
        horizontal=True
    )

st.divider()

def mostrar_seccion(codigo_seccion, titulo_seccion, emoji):
    items = [
        h for h in HERRAMIENTAS
        if h["seccion"] == codigo_seccion and (
            busqueda.lower() in h["titulo"].lower()
            or busqueda.lower() in h["descripcion"].lower()
            or busqueda.lower() in h["fuente"].lower()
        )
    ]

    st.subheader(f"{emoji} {titulo_seccion} ({len(items)})")

    if not items:
        st.info("No hay herramientas que coincidan con la búsqueda.")
        return

    cols = st.columns(3)
    for idx, item in enumerate(items):
        clase_card = "card-atmos" if codigo_seccion == "atmos" else "card-cca"
        clase_tag = "tag-atmos" if codigo_seccion == "atmos" else "tag-cca"

        html_card = f"""
        <a href="{item['url']}" target="_blank" rel="noopener noreferrer" class="meteo-card {clase_card}">
            <div>
                <div class="card-header">
                    <h4 class="card-title">{item['titulo']}</h4>
                    <span style="color:#94a3b8;">↗</span>
                </div>
                <p class="card-desc">{item['descripcion']}</p>
            </div>
            <div class="card-footer">
                <span class="{clase_tag}">{item['fuente']}</span>
                <span class="open-hint">Abrir herramienta →</span>
            </div>
        </a>
        """
        with cols[idx % 3]:
            st.markdown(html_card, unsafe_allow_html=True)

if filtro in ["Todas", "Dinámica Atmosférica"]:
    mostrar_seccion("atmos", "Dinámica Atmosférica", "🌀")
    st.write("")

if filtro in ["Todas", "Monitorización CCA"]:
    mostrar_seccion("cca", "Monitorización CCA", "🌡️")
