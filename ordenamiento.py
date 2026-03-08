def ordenamiento_burbuja(arreglo):
    n = len(arreglo)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arreglo[j] > arreglo[j + 1]:
                arreglo[j], arreglo[j + 1] = arreglo[j + 1], arreglo[j]
    return arreglo


def ordenamiento_insercion(arreglo):
    for i in range(1, len(arreglo)):
        key = arreglo[i]
        j = i - 1

        while j >= 0 and arreglo[j] > key:
            arreglo[j + 1] = arreglo[j]
            j -= 1

        arreglo[j + 1] = key

    return arreglo


def ordenamiento_seleccion(arreglo):
    n = len(arreglo)
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            if arreglo[j] < arreglo[min_idx]:
                min_idx = j
        arreglo[i], arreglo[min_idx] = arreglo[min_idx], arreglo[i]
    return arreglo