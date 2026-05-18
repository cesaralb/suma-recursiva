

def sumar_mayores_iguales(valor, lista):
    if len(lista) == 0:
        return 0

    if lista[0] >= valor:
        return lista[0] + sumar_mayores_iguales(valor, lista[1:])
    else:
        return sumar_mayores_iguales(valor, lista[1:])


numeros = [3, 8, 5, 10, 2, 7]
valor = 6

resultado = sumar_mayores_iguales(valor, numeros)

print("La suma es:", resultado)