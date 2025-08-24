nome_funcionario = input("Insira o nome do vendendor: ")

salario_fixo = float(input("Informe o salário fixo(Ex. 3500.00)"))
total_vendas = float(input("Informe o total em vendas(Ex.20000.00)"))

percentual_comissao = 0.15

comissao = total_vendas * percentual_comissao

salario_total = salario_fixo + comissao

print(f"Nome do funcionário: {nome_funcionario}")
print(f"Salário fixo: R${salario_fixo:.2f}")
print(f" Total de vendas R$ {total_vendas:.2f}")
print(f"Comissão: R$ {comissao:.2f}")
print(f"Salário Total: R$ {salario_total:.2f}")
