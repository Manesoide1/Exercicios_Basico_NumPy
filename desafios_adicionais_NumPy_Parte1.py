import numpy as np

def main ():
    #Criação Básica
    arr = np.arange(0, 10, 1)
    print(arr)

    #Array Booleano
    arr = np.full((3,3), True, dtype=bool)
    print(arr)

    #Extrair Ímpares
    arr = np.arange(0, 10, 1)
    arr = arr[arr % 2 == 1]
    print(arr)

    #Matriz Aleatória
    arr = np.random.randint(1, 101, size=(5,5))
    print(arr)

    #Soma por Coluna
    print(arr.sum(axis=0))

    #Máximo por Linha
    print(arr.max(axis=1))

    #Broadcasting Simples
    print(np.array([1, 2, 3, 4, 5]) + 2)

    #Concatenação
    a, b = np.array([1, 2, 3]), np.array([4, 5, 6])
    print(np.hstack((a, b)))

    #Inverter Array
    arr = np.array([10, 20, 30, 40])
    print(np.flip(arr))


main()