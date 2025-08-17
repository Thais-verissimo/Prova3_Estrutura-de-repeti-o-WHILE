salario_mensal = float(input('Qual o seu salário mensal? '))
meses_trabalhados = int(input('Quantos meses voçê trabalhou? '))

ferias_proporcionais = ((salario_mensal * meses_trabalhados) / 12)

print(f"Férias proporcionais de R$ {ferias_proporcionais:.2f}")