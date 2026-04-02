

import streamlit as st
from listar import listar_alunos
import pandas as pd # Se não tiver, use: pip install pandas

st.title("📋 Lista de Alunos - Banco de Dados")

if st.button("Carregar Alunos do pgAdmin"):
    dados = listar_alunos()
    
    if dados:
        # Criando uma tabela organizada
        # DataFrame do Pandas 
        df = pd.DataFrame(dados, columns=["ID", "Nome", "Data Nasc.", "CPF"])
        
        st.dataframe(df, use_container_width=True) # Mostra a tabela na tela
        st.success(f"Foram encontrados {len(dados)} alunos.")
    else:
        st.warning("O banco de dados está vazio ou não conectou.")