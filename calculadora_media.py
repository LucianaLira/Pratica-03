nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))
nota3 = float(input("Digite a terceira nota: "))
nota4 = float(input("Digite a quarta nota: "))

media = (nota1 * 2 + nota2 * 3 + nota3 * 4 + nota4 * 1)/10

print(f"Média: {media:.1f}")

if media >=7.0:
    print("Aluno Aprovado")
elif media < 5.0:
    print("Aluno reprovado")
else:
    print("Aluno em exame.")


exame = float(input("Digite a nota do exame."))

media_final = (media + exame) /2

if media_final >= 5.0:
    print("Aluno aprovado.")
else:
    print("Aluno reprovado.")

print(f"Média Final: {media_final:.1f}")

