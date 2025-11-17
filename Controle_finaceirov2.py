"""
 PROJETO: Sistema de Controle Financeiro com PySimpleGUI e SQLite
 DISCIPLINA: Introdução à Programação em Python

 EQUIPE DE DESENVOLVIMENTO:
 - João Victor ✅
 - Gabriel ✅


 DESCRIÇÃO:
 Este projeto foi desenvolvido como parte das atividades da
 disciplina de Introdução à Python, com o objetivo de aplicar
 conceitos de lógica de programação, estruturas de decisão,
 funções, manipulação de banco de dados (SQLite) e criação
 de interfaces gráficas utilizando a biblioteca PySimpleGUI.

 O sistema permite o cadastro, listagem, exclusão e cálculo
 de totais de receitas e despesas, armazenando as informações
 em um banco de dados local (movimentacoes.db)BY:JV.

============================================================
"""

import sqlite3
import PySimpleGUI as sg

# ================================
# BANCO DE DADOS
# ================================
def criar_tabela():
    conexao = sqlite3.connect('movimentacoes.db')
    cursor = conexao.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS movimentacoes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            valor REAL NOT NULL,
            data TEXT NOT NULL,
            tipo TEXT NOT NULL
        )
    ''')
    conexao.commit()
    conexao.close()


def cadastrar_movimentacao(nome, valor, data, tipo):
    conexao = sqlite3.connect('movimentacoes.db')
    cursor = conexao.cursor()
    cursor.execute(
        '''INSERT INTO movimentacoes (nome, valor, data, tipo) VALUES (?, ?, ?, ?)''',
        (nome, valor, data, tipo)
    )
    conexao.commit()
    conexao.close()


def listar_movimentacoes(tipo):
    conexao = sqlite3.connect('movimentacoes.db')
    cursor = conexao.cursor()
    cursor.execute('''SELECT id, nome, valor, data FROM movimentacoes WHERE tipo = ?''', (tipo,))
    dados = cursor.fetchall()
    conexao.close()
    return dados


def excluir_movimentacao(id_movimentacao):
    conexao = sqlite3.connect('movimentacoes.db')
    cursor = conexao.cursor()
    cursor.execute('DELETE FROM movimentacoes WHERE id = ?', (id_movimentacao,))
    conexao.commit()
    conexao.close()


def calcular_total_movimentacoes(tipo):
    conexao = sqlite3.connect('movimentacoes.db')
    cursor = conexao.cursor()
    cursor.execute('SELECT SUM(valor) FROM movimentacoes WHERE tipo = ?', (tipo,))
    total = cursor.fetchone()[0] or 0
    conexao.close()
    return total


criar_tabela()

# ================================
# INTERFACE
# ================================
sg.theme('DarkBlue14')  # Tema moderno

def cadastrar(tipo):
    layout = [
        [sg.Text(f'Cadastro de {tipo.capitalize()}', font=('Arial', 14, 'bold'))],
        [sg.Text('Nome:', size=(8, 1)), sg.Input(key='nome')],
        [sg.Text('Valor:', size=(8, 1)), sg.Input(key='valor')],
        [sg.Text('Data:', size=(8, 1)), sg.Input(key='data')],
        [sg.Button('Salvar', button_color=('white', '#007BFF')), sg.Button('Cancelar', button_color=('white', '#555'))]
    ]
    win = sg.Window(f'Cadastrar {tipo.capitalize()}', layout, element_justification='center')

    while True:
        e, v = win.read()
        if e in (sg.WIN_CLOSED, 'Cancelar'):
            break
        elif e == 'Salvar':
            if not v['nome'] or not v['valor'] or not v['data']:
                sg.popup('Preencha todos os campos!', title='Atenção', background_color='#FFBABA')
            else:
                try:
                    valor = float(v['valor'])
                    cadastrar_movimentacao(v['nome'], valor, v['data'], tipo)
                    sg.popup('Cadastro realizado com sucesso!', title='Sucesso', background_color='#B3FFB3')
                    break
                except ValueError:
                    sg.popup('O valor deve ser numérico.', title='Erro', background_color='#FFBABA')
    win.close()


def listar(tipo):
    registros = listar_movimentacoes(tipo)
    if not registros:
        sg.popup(f"Nenhuma {tipo} cadastrada.")
        return

    header = ['ID', 'Nome', 'Valor (R$)', 'Data']
    layout = [
        [sg.Table(values=registros, headings=header, auto_size_columns=True, justification='center',
                  num_rows=min(10, len(registros)), key='tabela')],
        [sg.Button('Excluir Selecionado', button_color=('white', '#E74C3C')), sg.Button('Fechar')]
    ]

    win = sg.Window(f'{tipo.capitalize()}s', layout, element_justification='center', resizable=True)
    while True:
        e, v = win.read()
        if e in (sg.WIN_CLOSED, 'Fechar'):
            break
        elif e == 'Excluir Selecionado':
            if v['tabela']:
                idx = v['tabela'][0]
                id_item = registros[idx][0]
                excluir_movimentacao(id_item)
                sg.popup('Item excluído com sucesso!')
                win.close()
                listar(tipo)  # Atualiza tabela
                break
            else:
                sg.popup('Selecione um item para excluir.')
    win.close()


def mostrar_total(tipo):
    total = calcular_total_movimentacoes(tipo)
    cor = '#2ECC71' if tipo == 'receita' else '#E74C3C'
    sg.popup(f"Total de {tipo}s: R$ {total:.2f}", title='Total', background_color=cor)


# ================================
# MENU PRINCIPAL
# ================================
menu_layout = [
    [sg.Text('💰 Controle Financeiro', font=('Arial', 20, 'bold'), justification='center')],
    [sg.HorizontalSeparator()],
    [sg.Text('Selecione uma opção abaixo:', font=('Arial', 12))],
    [sg.Button('➕ Cadastrar Receita', size=(25, 1), button_color=('white', '#27AE60'))],
    [sg.Button('📋 Listar Receitas', size=(25, 1), button_color=('white', '#2E86C1'))],
    [sg.Button('💵 Total de Receitas', size=(25, 1), button_color=('white', '#1ABC9C'))],
    [sg.Button('➖ Cadastrar Despesa', size=(25, 1), button_color=('white', '#E67E22'))],
    [sg.Button('📋 Listar Despesas', size=(25, 1), button_color=('white', '#8E44AD'))],
    [sg.Button('💰 Total de Despesas', size=(25, 1), button_color=('white', '#C0392B'))],
    [sg.HorizontalSeparator()],
    [sg.Button('🚪 Sair', size=(25, 1), button_color=('white', '#555555'))]
]

janela = sg.Window('💼 Controle Financeiro', menu_layout, element_justification='center', finalize=True)

while True:
    e, v = janela.read()
    if e in (sg.WIN_CLOSED, '🚪 Sair'):
        break
    elif e == '➕ Cadastrar Receita':
        cadastrar('receita')
    elif e == '📋 Listar Receitas':
        listar('receita')
    elif e == '💵 Total de Receitas':
        mostrar_total('receita')
    elif e == '➖ Cadastrar Despesa':
        cadastrar('despesa')
    elif e == '📋 Listar Despesas':
        listar('despesa')
    elif e == '💰 Total de Despesas':
        mostrar_total('despesa')

janela.close()
