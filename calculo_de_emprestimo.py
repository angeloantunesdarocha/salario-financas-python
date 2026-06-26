print()
nome=input(f"Qual seu nome? ")
print()
salario=float(input("Digite seu salário bruto: "))
prestacao=float(input("Digite o valor da prestação: "))
print()
if prestacao > (salario*0.20):
    print(f"{nome}, Empréstimo não concedido.")
    print()
else:
    print(f"{nome}, Empréstimo concedido.")
    print()