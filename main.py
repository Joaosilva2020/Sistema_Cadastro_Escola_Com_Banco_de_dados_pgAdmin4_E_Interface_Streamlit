import streamlit as st
from insert import cadastrar_aluno
from listar import listar_alunos

st.title("🏫 Sistema Escola Web")

# Isso cria os botões na lateral
menu = st.sidebar.selectbox("Opções", ["Cadastrar Aluno", "Listar Alunos"])

if menu == "Cadastrar Aluno":
    st.header("📝 Novo Cadastro")
    # No site, usamos campos de texto em vez de input()
    nome = st.text_input("Nome do Aluno")
    data_nasc = st.text_input("Data de Nascimento (DD/MM/AAAA)")
    cpf = st.text_input("CPF")
    
    if st.button("Salvar Aluno"):
        # Aqui chamamos sua função, mas você precisa ajustar o 
        # insert.py para receber esses nomes como variáveis
        st.success(f"Aluno {nome} cadastrado com sucesso!")

elif menu == "Listar Alunos":
    st.header("📋 Lista de Alunos")
    if st.button("Carregar Dados"):
        # Se sua listar_alunos() retornar uma lista, o site mostra assim:
        st.write("Conectando ao banco...")
        # dados = listar_alunos()
        # st.table(dados)