# Autor: Francisco Rodrigues
# Data: 05/07/2026
""" Escreva um programa que leia dois números e que pergunte qual a operação
 você deseja realizar. Você deve poder calcular soma(+), subtração(-),
 multiplicação(*) e divisão(/). Exiba o resultado da operação solicitada.
 """
# Declaração de Funções
def somar(num1, num2):
    return num1 + num2

def subtrair(num1, num2):
    return num1 - num2

def multiplicar(num1, num2):
    return num1 * num2

def dividir(num1, num2):
    return num1 / num2


def linha():
    print('-'*30)


# Loop do programa
while True:

    print('\t---------------------')
    print('\t|\033[32mCalculadora Simples\033[0m|')
    print('\t---------------------')
    # Entrada de dados
    while True:
        try:
            num1 = int(input('Digite o primeiro número: '))
            break
        except ValueError:
            print('\033[31mErro! Digite apenas números!\033[0m')
    
    operacao = input('[+]-Soma\n[-]-Subtração\n[*]-Multiplicação\n[/]-Divisão\nDigite a operação desejada: ')
    linha()
    # Loop para validação do segundo número
    while True:
        try:
            num2 = int(input('Digite o segundo número: '))            
            if operacao == '/' and num2 == 0:
                print('\033[31mErro! Não é possível dividir por zero! Digite outro valor!\033[0m')
                continue
            break # Sai do loop caso a condição acima seja aceita
        except ValueError:
            print('\033[31mErro! Digite apenas números!\033[0m')
    linha()
    # Estrutura condicional
    if operacao == '+':
        print(f'A soma de {num1} + {num2} é {somar(num1, num2):.2f}.\n')
    elif operacao == '-':
        print(f'A subtração entre os números {num1} e {num2} é {subtrair(num1, num2):.2f}.\n')
    elif operacao == '*':
        print(f'A multiplicação entre os números {num1} e {num2} é {multiplicar(num1, num2):.2f}.\n')
    elif operacao == '/':
        print(f'A divisão dos números {num1} por {num2} é {dividir(num1, num2):.2f}.\n')     
    else:
        print('Operação Inválida!\n')
    # Pausa para saber se deseja continuar
    pergunta = input('Deseja fazer outro cálculo? S ou N\nResposta: ')
    if pergunta.lower() == 'n':
        print('\nObrigado por utilizar um sistema\ndesenvolvido por Valérios TechLabs!\n')
        break

print('Fim do programa!')
"""Data: 05/07/2026 Importante: Na próxima atualização, modularizar todo o código criando funções, o que tornará o 
código mais limpo e fácil de ser reutilizado."""

"""Data: 07/07/2026 Importante: Modularização realizada com sucesso! Além de modular, ainda foi
realizado tratamento de erro a respeito de entrada inválida quando for solicitado a operação divisão."""

"""Lembrete: Na próxima atualização, aprender sobre interface gráfica para aplicar neste projeto.
Bem como criar uma calculadora científica."""