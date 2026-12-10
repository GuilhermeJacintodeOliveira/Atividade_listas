#Questao 1 funcoes
def calculo_area_circulo():
    r = float(input("insira o raio:"))
    return(3.14 *(r**2))

def calculo_area_triangulo():
    b = int(input("insira a base: "))
    a = int(input("insira a altura:"))
    return ((b*a)/2)

def calculo_area_retangulo():
    b = float(input("insira a base: *"))
    a = float(input("insira a altura: *"))
    return (b*a)

print("Calculo das areas de figuras geometricas")
print("1.circulo")
print("2.triangulo")
print("3.retangulo")

opcao = int(input("qual figura deseja calcular a area"))

if opcao == 1:
    print(calculo_area_circulo())
elif opcao == 2:
    print(calculo_area_triangulo())
elif opcao == 3:
    print(calculo_area_retangulo())
else:
    print("insira uma opção valida. ")
  
