nome = input('Digite seu nome: ')
ano_de_nascimento = int(input ('Digite seu ano de nascimento: '))

print(f'Olá, {nome}')
print(f'Olá, {ano_de_nascimento}')

print(type(nome))
print(type(ano_de_nascimento))

#conversão
ano_de_nascimento_int = int(ano_de_nascimento)

#Processamento
ANO_ATUAL = 2026
idade = ANO_ATUAL - ano_de_nascimento_int
# Saída formatada
print (f'Olá {nome}, sua idade é {idade} anos')
