"""MYAH Proyecto 1.5: visualizador exploratorio de curvas digitalizadas."""
import numpy as np
import matplotlib.pyplot as plt
import streamlit as st

CURVAS = {2: [(6.09, 20.68), (8, 21.02), (10, 21.31), (12, 21.46), (14, 21.55), (16, 21.48), (18, 21.4), (20, 21.35), (22, 21.28), (24, 21.22)], 5: [(6.14, 20.97), (8, 21.33), (10, 21.62), (12, 21.77), (14, 21.88), (16, 21.86), (18, 21.82), (20, 21.8), (22, 21.77), (24, 21.73)], 10: [(6.19, 21.26), (8, 21.57), (10, 21.91), (12, 22.06), (14, 22.17), (16, 22.15), (18, 22.13), (20, 22.11), (22, 22.08), (24, 22.06)], 25: [(6.14, 21.66), (8, 22.02), (10, 22.33), (12, 22.51), (14, 22.64), (16, 22.64), (18, 22.64), (20, 22.64), (22, 22.64), (24, 22.64)], 50: [(6.14, 22.08), (8, 22.44), (10, 22.8), (12, 23.02), (14, 23.17), (16, 23.22), (18, 23.24), (20, 23.26), (22, 23.28), (24, 23.31)], 75: [(6.09, 22.48), (8, 22.88), (10, 23.26), (12, 23.53), (14, 23.71), (16, 23.8), (18, 23.86), (20, 23.93), (22, 24.02), (24, 24.06)], 90: [(6.14, 22.88), (8, 23.31), (10, 23.75), (12, 24.08), (14, 24.35), (16, 24.46), (18, 24.6), (20, 24.73), (22, 24.86), (24, 24.97)], 95: [(6.09, 23.11), (8, 23.6), (10, 24.08), (12, 24.46), (14, 24.73), (16, 24.91), (18, 25.06), (20, 25.22), (22, 25.37), (24, 25.51)], 98: [(6.14, 23.46), (8, 23.95), (10, 24.46), (12, 24.8), (14, 25.11), (16, 25.33), (18, 25.55), (20, 25.77), (22, 25.97), (24, 26.22)]}
PERCENTILES = sorted(CURVAS)


def estimar_percentil(edad, longitud):
    valores = np.array([np.interp(edad, *np.array(CURVAS[p]).T) for p in PERCENTILES])
    if longitud < valores[0]:
        return "< P2"
    if longitud > valores[-1]:
        return "> P98"
    return f"P{np.interp(longitud, valores, PERCENTILES):.1f}"

st.set_page_config(page_title="MYAH Bilateral Plus", layout="wide")
st.title("MYAH | Proyecto 1.5 Bilateral Plus")
st.caption("Visualización exploratoria de curvas digitalizadas. No es software MYAH oficial ni un modelo clínicamente validado.")
with st.form("mediciones"):
    edad = st.number_input("Edad (años)", min_value=6.2, max_value=24.0, value=10.0, step=0.1, format="%.1f")
    c1, c2 = st.columns(2)
    with c1:
        st.subheader("Ojo derecho (OD)")
        al_od = st.number_input("Longitud axial OD (mm)", 18.0, 32.0, 24.0, 0.01, format="%.2f")
        se_od = st.number_input("Equivalente esférico OD (D)", -20.0, 15.0, -1.0, 0.25, format="%.2f")
    with c2:
        st.subheader("Ojo izquierdo (OI)")
        al_oi = st.number_input("Longitud axial OI (mm)", 18.0, 32.0, 24.0, 0.01, format="%.2f")
        se_oi = st.number_input("Equivalente esférico OI (D)", -20.0, 15.0, -1.0, 0.25, format="%.2f")
    tratamiento = st.selectbox("Tratamiento", ["Sin tratamiento", "Atropina", "Lentes de control de miopía", "Ortoqueratología", "Combinado", "Otro"])
    st.form_submit_button("Actualizar gráfico", type="primary")

fig, ax = plt.subplots(figsize=(11, 6))
colores = plt.cm.viridis(np.linspace(0.12, 0.88, len(PERCENTILES)))
for p, color in zip(PERCENTILES, colores):
    puntos = np.array(CURVAS[p])
    xx = np.linspace(puntos[:, 0].min(), puntos[:, 0].max(), 250)
    yy = np.interp(xx, puntos[:, 0], puntos[:, 1])
    ax.plot(xx, yy, color=color, linewidth=1.8, label=f"P{p}")
ax.scatter([edad], [al_od], color="#d62728", s=105, marker="o", edgecolor="white", linewidth=1.2, zorder=5, label="OD")
ax.scatter([edad], [al_oi], color="#1769aa", s=110, marker="D", edgecolor="white", linewidth=1.2, zorder=5, label="OI")
ax.set(xlabel="Edad (años)", ylabel="Longitud axial (mm)", title="Curvas percentilares digitalizadas y mediciones bilaterales")
ax.set_xlim(6, 24.5)
ax.set_ylim(min(20, al_od - 0.4, al_oi - 0.4), max(27, al_od + 0.4, al_oi + 0.4))
ax.grid(alpha=0.2)
ax.legend(ncol=6, fontsize=8, loc="upper center", bbox_to_anchor=(0.5, -0.13))
fig.tight_layout()
st.pyplot(fig, clear_figure=True)

st.subheader("Resultados")
r1, r2 = st.columns(2)
with r1:
    st.metric("OD: percentil estimado", estimar_percentil(edad, al_od))
    st.write(f"AL: {al_od:.2f} mm | SE: {se_od:+.2f} D")
with r2:
    st.metric("OI: percentil estimado", estimar_percentil(edad, al_oi))
    st.write(f"AL: {al_oi:.2f} mm | SE: {se_oi:+.2f} D")
st.write(f"**Tratamiento registrado:** {tratamiento}")
st.info("Los percentiles se interpolan a partir de coordenadas digitalizadas de una versión anterior del proyecto. No deben usarse para decisiones clínicas sin validación independiente. El equivalente esférico y el tratamiento son campos descriptivos, no modifican el percentil.")
