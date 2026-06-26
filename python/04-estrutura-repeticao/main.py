# Laço externo: mantém o programa rodando enquanto o usuário quiser
continuar = 'sim'
while continuar == 'sim':
    numero = int(input('Digite um número: '))
    print(f'\n Tabuada do {numero} ')

    # Laço interno: gera as 10 linhas da tabuada
    for i in range(1, 11):
        print(f'{numero} x {i:2} = {numero * i:3}')
   
    print()
    continuar = input('Deseja ver outra tabuada? (sim / não): ')
print('Até logo!')
