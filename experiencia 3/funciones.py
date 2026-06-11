#Sin parametros - sin retorno
def sumar():
    "Esta funcion muestra la suma de 10 + 10."
    print(10 + 10)

sumar()

#Con parametros - sin retorno
def restar(n1:int,n2:int):
    print(n1-n2)

restar(100,5)

#Sin parametros - con retorno
def dividir()->float:
    return 1000/100

resultado = dividir()
print(resultado)
print(dividir())


#Con parametros - con retorno
def multiplicar(n1:int,n2:int)->int:
    "Esta funcion multiplica dos numeros enteros."
    return n1 * n2

print(multiplicar(10,10))

