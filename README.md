📊 Sistema de Controle Financeiro — PySimpleGUI + SQLite

Este projeto foi desenvolvido como parte das atividades da disciplina Introdução à Programação em Python, com foco em aplicar conceitos fundamentais de lógica de programação, manipulação de banco de dados e criação de interfaces gráficas.

🧑‍💻 Equipe de Desenvolvimento

João Victor

Gabriel

📘 Sobre o Projeto

Este sistema foi criado durante as aulas da disciplina Introdução à Programação em Python, como uma atividade prática para consolidar os conhecimentos apresentados ao longo do curso.

O objetivo principal foi construir uma aplicação funcional que integrasse:

Estruturas de decisão

Funções

Manipulação de banco de dados com SQLite

Desenvolvimento de interface gráfica com PySimpleGUI

O projeto permite realizar um controle financeiro simples, registrando receitas e despesas, exibindo listagens e calculando totais de forma prática.

Todo o código foi produzido pelos próprios alunos, aplicando os aprendizados adquiridos nas aulas e evoluindo o projeto de forma incremental.

🧮 Funcionalidades

✔ Cadastrar receitas
✔ Cadastrar despesas
✔ Listar movimentações
✔ Excluir entradas do banco de dados
✔ Calcular totais de receitas e despesas
✔ Banco de dados local (SQLite) automático
✔ Interface simples e funcional criada com PySimpleGUI

🗂️ Estrutura do Banco de Dados

O sistema utiliza um banco SQLite chamado movimentacoes.db contendo a tabela:

Campo	Tipo	Descrição
id	INTEGER	Identificador único
nome	TEXT	Nome da receita ou despesa
valor	REAL	Valor monetário
data	TEXT	Data informada pelo usuário
tipo	TEXT	receita ou despesa
🖥️ Como Executar o Projeto
1️⃣ Instale as dependências:
pip install PySimpleGUI

2️⃣ Execute o arquivo principal:
python nome_do_arquivo.py


O banco de dados será criado automaticamente ao iniciar o programa.

💼 Tecnologias Utilizadas

Python 3

PySimpleGUI

SQLite

Estruturas e fundamentos de lógica de programação

📜 Licença

Este é um projeto educacional desenvolvido para fins de aprendizagem durante a disciplina de Introdução à Programação em Python.
