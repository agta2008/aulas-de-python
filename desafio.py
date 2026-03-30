idade = input("Digite sua idade ")

if idade < 16:
    print("VOce nao pode votar")

if (idade >= 16 && idade >= 18) || idade > 70:
    print("seu voto nao e obrigatorio")
    
if (idade > 18 && idade < 70):
    print("voce e obrigado a votar")