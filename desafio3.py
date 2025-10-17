#IMC

peso = float(input("Digite o seu peso. "))
altura = float(input("Digite sua altura: "))

imc = peso /(altura * altura)

if imc < 18.5:
    print("O paciente está abaixo do peso.")
elif 18.5 <= imc <= 24.9:
    print("O paciente está com o peso normal.")
elif 25 <= imc <= 29.9:
    print("O paciente está com sobrepeso.")
elif 30 <= imc <= 34.9:
    print("O paciente está com obesidade grau 1.")
elif 35 <= imc <= 39.9:
    print("O paciente está com obesidade grau 2")
else:
    print("O paciente está com obeside grau 3.")