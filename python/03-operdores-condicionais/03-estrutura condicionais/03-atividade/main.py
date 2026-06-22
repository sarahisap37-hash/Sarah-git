# Recebe a cor do semáforo
cor = input("Digite a cor do semáforo: ")

# Recebe se é pedestre ou motorista
tipo = input("Você é pedestre ou motorista? ")


# Verifica a cor informada
if cor == "verde":
    print("Pode avançar com atenção.")

elif cor == "amarelo":
    print("Atenção! Prepare-se para parar.")

elif cor == "vermelho":
    # Situação 
    if tipo == "pedestre":
        print("Você pode atravessar com atenção.")
    else:
        print("Pare! Aguarde o sinal verde.")

else:
    print("Cor inválida. Digite verde, amarelo ou vermelho.")