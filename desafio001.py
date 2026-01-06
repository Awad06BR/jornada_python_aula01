#Calculo de Bonus com entrada do usuario

#Solicite ao usuario que entre com o nome
nome = input("Informe o seu nome: ")

#Solicite ao usuario que entre com o valor do salario
salario = float(input("Informe o seu salario: "))

#Solicite ao usuario que entre com o valor do Bonus
bonus = float(input("Informe o seu bonus:"))


#faça o calculo do Bonus
#Formula 1000 + Salario * Bonus

novo_salario = 1000+salario+bonus


# Retorne ao usuario o valor do bonus
print(f"{nome}, seu novo novo salario é igual à: {novo_salario}")