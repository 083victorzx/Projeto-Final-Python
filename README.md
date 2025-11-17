📊 Sistema de Controle Financeiro — PySimpleGUI + SQLite

Um projeto desenvolvido durante as aulas da disciplina Introdução à Programação em Python, com o objetivo de aplicar lógica de programação, banco de dados SQLite e criação de interfaces gráficas utilizando PySimpleGUI.

👨‍💻 Equipe de Desenvolvimento
Nome	Função
João Victor	Desenvolvimento
Gabriel	Desenvolvimento
📘 Sobre o Projeto

Este sistema foi construído durante as aulas da disciplina Introdução à Programação em Python, como uma atividade prática para consolidar os principais conteúdos vistos em sala.

O projeto integra conceitos como:

🧠 Estruturas condicionais e funções

🗃️ Manipulação de banco de dados com SQLite

🖥️ Criação de interfaces gráficas com PySimpleGUI

📂 Organização de código e modularização

O objetivo da aplicação é permitir que o usuário faça um controle financeiro simples, registrando receitas e despesas, listando informações cadastradas e calculando totais automaticamente.

Todo o sistema foi desenvolvido pelos alunos, evoluindo progressivamente ao longo das aulas.

🧮 Funcionalidades

✔ Cadastrar receitas
✔ Cadastrar despesas
✔ Listar movimentações
✔ Excluir registros
✔ Calcular totais por categoria
✔ Banco de dados automático (SQLite)
✔ Interface amigável feita com PySimpleGUI

🗂️ Estrutura do Banco de Dados

O banco SQLite (movimentacoes.db) contém apenas uma tabela:

Tabela: movimentacoes
Campo	Tipo	Descrição
id	INTEGER	Identificador único
nome	TEXT	Nome da movimentação
valor	REAL	Valor monetário
data	TEXT	Data informada pelo usuário
tipo	TEXT	"receita" ou "despesa"
🖥️ Como Executar o Projeto
1️⃣ Instale as dependências
pip install PySimpleGUI

2️⃣ Execute o programa
python nome_do_arquivo.py


O banco de dados será criado automaticamente na primeira execução.

💼 Tecnologias Utilizadas

🐍 Python 3

🖼️ PySimpleGUI

🗄️ SQLite

📚 Lógica de Programação

📜 Licença

Este é um projeto educacional, desenvolvido exclusivamente para fins de aprendizagem dentro da disciplina Introdução à Programação em Python.
