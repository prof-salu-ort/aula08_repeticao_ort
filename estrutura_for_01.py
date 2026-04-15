#A estrutura FOR repete a execução de um trecho de codigo um determinado numero de vezes

#Imprimir os 10 primeiros numeros inteiros positivos
#range --> (inicio [inclusivo], fim [exclusivo], incremento)
for x in range(1, 11, 1):
    #O parametro end, indica o que sera feito apos cada impressão.
    #Por padrão o end, pula uma linha a cada impressão.
    print(x, end=' ')

print()

#Imprimir os valores multiplos de 3 entre 3 e 32
for x in range(3, 33, 3):
    print(x, end=' ')

print()
# Imprimir todos o valores inteiros entre 40 e -10.
# Sem quebra de linha.
for x in range(40, -11, -1):
    print(x, end=' ')

#Crie um programa que capture a idade de 10 pessoas
#range --> com apenas um valor. 
#começar do zero, vai ate o final -1, incremento de 1
print()
for x in range(10):
    pass
    #idade = int(input('Informe a sua idade: '))
    #print(idade)

#break --> para a execução do estrutura de repetição
#Crie um programa que imprima os numeros entre 1 e 10
#Pare toda a impressão caso encontre o valor 7
for x in range(1, 11):
    if x == 7:
        break
    print(x, end=' ')

print()
#continue --> pula para a proxima execução da estrutura de repetição 
#break --> para a execução do estrutura de repetição
#Crie um programa que verifique os numeros entre 1 e 10
#E pule a impressao  caso o valor encontrado seja o valor 7
for x in range(1, 11):
    if x == 7:
        continue
    print(x, end=' ')

print()