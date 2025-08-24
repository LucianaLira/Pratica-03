# Variáveis (Entrada)
peso = float(input("Digite seu peso em KG(Ex.70.5): "))
altura = float(input("Digite sua altura em metros (Ex. 1.85): "))

# Cáculo do IMC
imc = peso / (altura ** 2)

# Classificação 
if imc < 18.5:
    classificacao = "Abaixo do peso"
elif imc < 25:
    classificacao = "Peso normal"
elif imc < 30:
    classificacao = "Sobrepeso"
else: 
    classificacao = "Obeso"

#print(f"Seu IMC é {imc: .1f}")
#print(f"Classificação: {classificacao}")

print(f"""
Seu IMC é {imc: .1f}
Classificação: {classificacao}
""")


