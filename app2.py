import random

num_secreto = random.randint(1,10)
tentativas = 0


while True:
    
    try:
        palpite = int(input("Digite um número de 1 a 10:"))
        tentativas += 1        

        if num_secreto == palpite:
            print(f"O numero secreto é {num_secreto}")
            print(f"Vc acertou o número em {tentativas} tentativas!")
            break
        else:
            print("Errou tente novamente")
            
    except ValueError:
    
        print("Digite um número válido")