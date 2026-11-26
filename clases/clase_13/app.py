import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt 
from scipy import stats

st.set_page_config(page_title= "COTIZADOR - MASDFR - Ejemplo profesor", layout="wide")
st.title("Cotizador de prima version 1")

@st.cache_data
def cargar_datos(ruta):
    return pd.read_parquet(ruta)

datos = cargar_datos( "../../entregas/0_profesor/inputs/cartera_ejemplo_autos.parquet")

tab_uni, tab_multi = st.tabs(["Univariado", "Multivariado"])


with tab_uni: 
    expo = datos["exposicion"].sum()
    N = int(datos["num_siniestros"].sum())
    freq = N/expo
    sev = datos["monto_total_siniestros"].sum()/ N

    c1, c2, c3, c4 = st.columns(4)

    c1.metric( "Exposicion", f"{expo:,.0f}")
    c2.metric( "Num siniestros", f"{N:,}")
    c3.metric( "Frecuencia", f"{freq:.4f}")
    c4.metric( "Severidad", f"${sev:,.0f}")


    lam = datos["num_siniestros"].mean()
    ks = np.arange( 0, datos["num_siniestros"].max()+1)

    fig, ax = plt.subplots(figsize = (5.4, 3.3))
    ax.hist(datos["num_siniestros"], bins = np.arange(-.5, ks.max()+1.5), density= True, alpha = 0.6, label= "Observado")
    ax.plot( ks, stats.poisson(lam).pmf(ks), "o-", label = f"Possion(lambda ={lam:.3f})")
    ax.legend();st.pyplot(fig)

    ### Prima pura

    pp_emp = datos[ "monto_total_siniestros"].sum()/expo
    pp_prod = freq * sev
    p1,p2 = st.columns(2)

    p1.metric ( "Prima pura directa", f"${pp_emp:,.2f}")
    p2.metric ( "Prima pura (freq x sev)", f"${pp_prod:,.2f}")

    ## Deducible y coaseguro

    ded = st.select_slider("Deducible", options=[0,5000,10000,20000,30000], value = 5000)
    coa = st.select_slider("Coaseguro", options = [0.0,0.10, 0.20, 0.30], value = 0.0)

    X = datos["monto_promedio_siniestro"].dropna().values

    pago = (1-coa) * np.maximum(X-ded,0)
    pp_aj = freq * pago.mean()

    st.metric( "Prima pura ajustada", f"${pp_aj:,.2f}", delta = f"{pp_aj/pp_emp-1:+.1%}")


    ### Prima tarifd

    g_lo = 0.219 + 0.04 + 0.05
    g_hi = 0.231 + 0.05 + 0.06

    st.metric ( "Tarida ( recargos min.)", f"${pp_emp/(1-g_lo):,.2f}")
    st.metric ( "Tarida ( recargos max.)", f"${pp_emp/(1-g_hi):,.2f}")
    
with tab_multi:
    sexo = st.selectbox("sexo", ["(todos)"] + sorted(datos["sexo"].unique()))
    uso = st.selectbox("uso", ["(todos)"] + sorted(datos["uso"].unique()))
    seg = datos.copy()
    
    if sexo != "(todos)": seg = seg[seg["sexo"] ==sexo]
    if uso != "(todos)": seg = seg[seg["uso"] ==uso]
    
    n = len(seg)
    if n == 0:
        st.error( "No hay ninguna póliza con ese perfil")
    else:
        pp_seg = seg["monto_total_siniestros"].sum() / seg["exposicion"].sum()
        st.metric("Prima pura del segmento", f"${pp_seg:,.2f}")
        if n < 100:
            st.warning(f"Solo {n} polizas: prima poco creible")
