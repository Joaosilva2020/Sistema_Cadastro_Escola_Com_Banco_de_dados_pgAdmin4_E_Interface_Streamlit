🏫 Sistema de Gestão Escolar (CRUD)
Este é um sistema de gerenciamento de alunos desenvolvido em Python, utilizando PostgreSQL como banco de dados e uma interface moderna baseada em Web via Streamlit. O projeto permite realizar as operações básicas de cadastro, listagem, atualização e exclusão de alunos.

🚀 Tecnologias Utilizadas
Linguagem: Python 3.12+

Interface: Streamlit (Interface Web Local)

Banco de Dados: PostgreSQL (Acessado via pgAdmin4)

Driver de Conexão: Psycopg2-binary

Manipulação de Dados: Pandas

🛠️ Pré-requisitos
Antes de começar, você precisará ter instalado em sua máquina:

Python instalado.

PostgreSQL rodando (com um banco de dados chamado escola).

Uma tabela chamada alunos com a seguinte estrutura:

SQL
CREATE TABLE alunos (
    id SERIAL PRIMARY KEY,
    nome VARCHAR(100),
    data_nascimento DATE,
    cpf VARCHAR(14)
);
📦 Como Instalar e Rodar
Siga os passos abaixo no seu terminal (Linux/Ubuntu/Mint):

1. Clonar ou Acessar a pasta
Entre na pasta do projeto onde estão os arquivos .py.

2. Criar e Ativar o Ambiente Virtual (Venv)
O ambiente virtual isola as bibliotecas para evitar conflitos com o sistema:

Bash
# Instala o suporte necessário (se não tiver)
sudo apt install python3.12-venv -y

# Cria o ambiente
python3 -m venv venv

# Ativa o ambiente
source venv/bin/activate
3. Instalar as Dependências
Com o ambiente ativo (venv), instale os pacotes necessários:

Bash
pip install streamlit psycopg2-binary pandas
4. Configurar a Conexão
Abra o arquivo conexao.py e certifique-se de que as credenciais do seu PostgreSQL estão corretas:

Host: localhost

Database: escola

User: postgres

Password: (sua senha do pgAdmin)

5. Iniciar a Interface Web
Para rodar o sistema com a interface no navegador, utilize o comando:

Bash
streamlit run interface.py
Nota: O sistema abrirá automaticamente em seu navegador padrão no endereço http://localhost:8501.

🖥️ Funcionalidades da Interface
🏠 Home: Visão geral do sistema.

📝 Cadastro: Formulário intuitivo para inserir novos alunos com calendário para data de nascimento.

📋 Listagem: Tabela dinâmica que puxa dados em tempo real do pgAdmin.

⚙️ Manutenção: Opções para atualizar dados ou excluir registros.

📁 Estrutura do Projeto
interface.py: Código principal da interface Streamlit.

conexao.py: Script de conexão com o banco PostgreSQL.

insert.py, listar.py, update.py, delete.py: Módulos de lógica do banco de dados.

venv/: Pasta do ambiente virtual (não deve ser enviada para o GitHub).

💡 Dicas de Uso
Sempre mantenha o terminal aberto enquanto usa o sistema na web.

Para parar o sistema, pressione Ctrl + C no terminal.

Caso mude algo no banco pelo pgAdmin, basta clicar em "Atualizar" na interface web para ver as mudanças.
