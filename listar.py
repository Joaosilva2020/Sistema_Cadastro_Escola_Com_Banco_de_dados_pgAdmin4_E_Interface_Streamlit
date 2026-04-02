from conexao import conectar_banco

def listar_alunos():
    conn = conectar_banco()
    cursor = conn.cursor()
    
    # Busca no banco
    cursor.execute("SELECT id, nome, data_nascimento, cpf FROM alunos ORDER BY id ASC")
    dados = cursor.fetchall() # Isso pega todas as linhas
    
    cursor.close()
    conn.close()
    
    return dados #  Retornar os dados para o Streamlit