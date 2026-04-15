#Estrutura de repetição que executa um trecho de 
#codigo ate que uma condição deixe de ser verdade.

#Criar um programa que imprima a idade de uma pessoa.
# O programa deve repetir ate que a idade informada 
# seja -1

idade = -1

while idade != -1:
    idade = int(input('Informe a idade: '))
    print('Idade informada:', idade)

#Criar um programa que imprima uma mensagem 
#informada pelo usuario. O programa deve imprimir 
#as mensagens ate que seja informada a palavra sair.
mensagem = ''

while mensagem != 'sair':
    mensagem = input('Informe a mensagem: ')
    print('Mensagem: -->', mensagem)

while True:
    mensagem = input('Informe a mensagem: ')
    if mensagem.lower() == 'sair':
        break
    print('Mensagem: -->', mensagem)
