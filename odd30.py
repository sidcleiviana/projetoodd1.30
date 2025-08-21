import streamlit as st
import pandas as pd

# =============================
# Dados da primeira tabela
# =============================
data = {
    "DATA": [
        "21/08/2025", "22/08/2025", "23/08/2025",
        "24/08/2025", "25/08/2025", "26/08/2025",
        "27/08/2025", "28/08/2025", "29/08/2025",
        "30/08/2025", "31/08/2025", "01/09/2025",
        "02/09/2025", "03/09/2025", "04/09/2025"
    ],
    "INVESTIMENTO": [
        5.60, 7.28, 9.46, 12.30, 15.99,
        20.79, 27.03, 35.14, 45.69,
        59.40, 77.22, 100.39, 130.51,
        169.66, 220.56
    ],
    "RETORNO DIÁRIO": [
        7.28, 9.46, 12.30, 15.99, 20.79,
        27.03, 35.14, 45.69, 59.40,
        77.22, 100.39, 130.51, 169.66,
        220.56, 286.73
    ],
    "BATIDA": [False]*15
}

df = pd.DataFrame(data)

# =============================
# Dados da segunda tabela (tipos apostas)
# =============================
tipos_data = {
    "TIPOS": [
        "GOLS -3.5", "GOLS +0.5 1T", "GOLS +0.5 J",
        "GOLS +1.5 J", "DUPLA CHANCE", "GOLS -1.5 1T"
    ],
    "QTD": [""]*6
}
df_tipos = pd.DataFrame(tipos_data)

# =============================
# Layout Streamlit
# =============================
st.set_page_config(page_title="Projeto ODD 1.30", layout="wide")

st.title("📊 Projeto ODD 1.30")

# Primeira tabela (principal)
st.subheader("📅 Controle de Investimentos")
edited_df = st.data_editor(df, num_rows="dynamic")

# Segunda tabela (tipos apostas)
st.subheader("🎯 Tipos de Apostas")
edited_tipos = st.data_editor(df_tipos, num_rows="dynamic")

# Link para Betano
st.markdown("🔗 [Abrir Betano](https://www.betano.bet.br)", unsafe_allow_html=True)
