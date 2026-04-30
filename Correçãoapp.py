#Questão 1

n1 = float(input("Digite o primeiro número: "))
n2 = float(input("Digite o segundo número: "))

Resultado = n1 / n2

print("A divisão dos números é: ", Resultado)

#Questão 2

fahrenheit = float(input("Digite uma temperatura em fahrenheit para converter para celsius:  "))

celsius = (fahrenheit - 32)/1.8

print("A temperatura em celsius é: ", celsius)

#Questão 3

dólar = float(input("Digite um valor em dólar para converter para real: "))

real = dólar * 5
print("O valor em real é: ", real)

#Questão 4
n1 = float(input('Digite o primeiro número: '))
n2 = float(input('Digite o segundo número: '))
n3 = float(input('Digite o terceiro número: '))

media = (n1 + n2 + n3) / 3
print(f'Média: {media}')

#Questão 5
nome = input('Digite o seu nome de usuário: ')
print(f"Tipo de dado: {type(nome)}")

#Questão 6

Lista = []
for i in range(10):

    num = int(input(f"numero {i+1}: "))
    Lista.append(num * 2)
    print(Lista)

#Questão 7

n1 = float(input('Digite o primeiro número: '))
n2 = float(input('Digite o segundo número: '))
if n2 < n1:
 print('O segundo número é menor do que o primeiro')
else: 
 print('o segundo número NÃO é menor do que o primeiro')

 #Questão 8

 nome1 = input('Digite o nome de usuário 1: ')
 sobrenome1 = input('Digite o sobrenome do usuário 1: ')
 nome2 = input('Digite o nome de usuário 2: ')
 sobrenome2 = input('Digite o sobrenome do usuário 2: ')

 print(f'A ordem é {nome1} {sobrenome2} e {nome2} {sobrenome1}')

 #Questão 9

 n1 = int(input('Digite um número: '))
 metade = n1 / 2
 print(f'A metade do número é: {metade}')

 #Questão 10

 altura = int(input('Digite em metros a altura: '))
 largura = int(input('Digite em metros a  largura: '))

 area = altura * largura
print(f'A área do retângulo é: {area} metros quadrados')

#Questão 11
"""
split() recordar
[] = Lista
"""
n = int(input("Digite um número inteiro: "))
print(f"antecessor: {n - 1} e sucessor: {n + 1}")

#Questão 12

n = float(input("Digite um número: "))

dobro = n * 2
triplo = n * 3
raiz = n ** (1/2)

print(f"O dobro do número é: {dobro}")
print(f"O triplo do número é: {triplo}")
print(f"A raiz quadrada do número é: {raiz}")