"""
Criar um programa que:

pergunte o preço de um produto;

pergunte o percentual de desconto (ex: 10%);

calcule e mostre o valor final com desconto.
"""

def CalculadoraDesconto():

    try:
        valor_produto = float(input('Informe o valor do Produto: '))
        percentual_desconto = float(input('Informe o desconto em porcentagem (%): '))

    except ValueError:
        print("Entrada inválida, digite apenas nuumeros")
        return

    if valor_produto <= 0:
        print('O valor do produto informado é inválido, favor verificar')

    else:
        valor_final =  valor_produto - (valor_produto * percentual_desconto / 100)
        desconto_aplicado = valor_produto - valor_final

        print(f"O valor do produto é de R$ {valor_produto:.2f}")
        print(f"O percentual de desconto é de {percentual_desconto}%")
        print(f"O valor final do produto com desconto é de R$ {valor_final:.2f}")
        print(f"O valor do desconto foi de R$ {desconto_aplicado:.2f}")



