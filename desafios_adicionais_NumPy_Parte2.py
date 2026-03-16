import numpy as np

def main():
    #Temperaturas Médias
    arr = np.array([22, 24, 23, 25, 27, 23, 24])
    print(arr.mean())
    print(arr.max())

    #Análise de Vendas Mensais
    arr = np.random.randint(50, 201, size=(3,4))
    print(arr.sum(axis=1))

    #Pontuações de Teste
    arr = np.random.randint(0, 101, size=10)
    print(arr.max())
    print(arr.min())

    #Dados de Sensores
    arr = np.random.rand(20)
    print(arr[(arr > 0.7)])

    #Preços de Ações
    arr = np.random.uniform(118, 123, size=5)
    arr = np.round(arr, 2)
    arrHoje = arr[1:]
    arrOntem = arr[:-1]
    variacoes = ((arrHoje - arrOntem) / arrOntem) * 100
    variacoes = np.round(variacoes, 1)
    print(variacoes)

    #Matriz Identidade
    arr = np.eye(4, dtype=int)
    print(arr)

    #Criação com Zeros e Uns
    arr0, arr1 = np.zeros((3,3), dtype=int), np.ones((2,5), dtype=int)
    print(arr0)
    print(arr1)

    #Redimensionar para Imagem
    arr = np.random.randn(25)
    arr[arr < 0] = arr[arr < 0] * -1
    print(arr.reshape(5,5))

    #Filtrar Números Pares
    arr = np.arange(10)
    print(arr[arr % 2 == 0])

    #Soma Acumulada
    arr = np.array([1, 2, 3, 4, 5])
    print(arr.sum())

    #Valores Únicos
    arr = np.array([1, 2, 2, 3, 4, 4, 4, 5])
    print(np.unique(arr))

    #Interpolação Linear
    arr = np.linspace(0, 10, 5)
    print(arr)

    #Média Ponderada
    arrNotas, arrPesos = np.array([80, 90, 70]), np.array([0.3, 0.5, 0.2])
    print((arrNotas * arrPesos).sum())

    #Transposição de Dados
    arr = np.random.randint(0, 11, (2,3))
    print(arr.T)

    #Inverter Eixos
    arr = np.random.randint(0, 11, (3,4))
    print(arr)
    print(np.flip(arr, axis=1))

    #Comparação Elemento a Elemento
    a = np.array([1, 2, 3])
    b = np.array([3, 2, 1])
    arr = a[a == b]
    print(arr)

    #Máscara de Condição
    arr = np.random.randint(0, 101, 10)
    print(arr[arr > 50])

    #Contagem de Valores
    arr = np.array([1, 7, 3, 7, 5, 7])
    print(np.sum(arr == 7))

    #Arredondamento
    arr = np.array([1.23, 2.78, 3.50, 4.11])
    arr = (np.round(arr).astype(int))
    print(arr)

    #Combinar Arrays
    a = np.array([1, 2, 3])
    b = np.array([4, 5, 6])
    arr = np.vstack((a, b))
    print(arr)

main()