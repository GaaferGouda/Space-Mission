import streamlit as st
import math

# ---------- Page Config ----------
st.set_page_config(page_title="Spherical Triangle Solver", layout="centered")

# ---------- Background (Earth-style) ----------
st.markdown("""
<style>
.stApp {
    background: radial-gradient(circle at center, #1e3c72 0%, #0b1d3a 45%, #020b1c 70%, #000814 100%);
    background-attachment: fixed;
}
.block-container {
    background: rgba(0, 20, 60, 0.65);
    border-radius: 20px;
    padding: 2rem;
    box-shadow: 0 0 40px rgba(0,150,255,0.3);
}
h1, h2, h3, label { color: #e6f1ff !important; }
</style>
""", unsafe_allow_html=True)

# ---------- Title ----------
st.title("🌍 Spherical Triangle Solver")
st.caption("Solve using Sine Law or Cosine Law")
st.divider()

# ---------- Law Selection ----------
law = st.selectbox("Choose Law", ["Cosine Law (Sides)", "Sine Law"])

# ---------- Input ----------
col1, col2 = st.columns(2)

with col1:
    a = st.number_input("a (degrees)", min_value=0.01, max_value=180.0, value=60.0)

with col2:
    b = st.number_input("b (degrees)", min_value=0.01, max_value=180.0, value=70.0)

C_known = st.number_input("C (degrees)", min_value=0.01, max_value=180.0, value=90.0)

# ---------- Solve ----------
if st.button("🧮 Solve"):
    try:
        a_r, b_r, C_r = map(math.radians, [a, b, C_known])

        if law == "Cosine Law (Sides)":
            cos_c = math.cos(a_r)*math.cos(b_r) + math.sin(a_r)*math.sin(b_r)*math.cos(C_r)
            c = math.degrees(math.acos(cos_c))
            st.success(f"✅ Side c ≈ **{c:.4f}°**")

            with st.expander("📐 Steps"):
                st.latex(r"\\cos c = \cos a \cos b + \sin a \sin b \cos C")
                st.latex(rf"c \approx {c:.4f}^\\circ")

        else:
            sinA = math.sin(a_r)
            sinB = math.sin(b_r)
            sinC = math.sin(C_r)

            ratio = sinA / sinC
            b_calc = math.degrees(math.asin(ratio * sinB))

            st.success(f"✅ Solved angle using sine law")

            with st.expander("📐 Steps"):
                st.latex(r"\\frac{\sin A}{\sin a} = \frac{\sin C}{\sin c}")

    except Exception:
        st.error("Invalid values or no solution")

# ---------- Footer ----------
st.markdown("---")
st.markdown("**Spherical Trigonometry • Earth Geometry 🌐**")