import numpy as np

def main ():
    arr = np.random.randint(100,500,12)
    print(f'Array com números aleatórios: {arr}\n')

    arr = arr.reshape(3,4)
    print(f'Array redimensionado como uma matriz: \n{arr}\n')

    vendas_semana = arr.sum(axis=1)

    for i in range(3):
        print(f'Vendas da semana {i+1}: {vendas_semana[i]}')

    print()

    media_colunas = arr.mean(axis=0)
    for i in range(4):
        print(f'Média coluna {i + 1}: {media_colunas[i]}')

    print()

    vendas_mais_400 = arr[arr > 400]
    print(f'Quantos dias houveram mais de 400 vendas: {len(vendas_mais_400)}')

main()