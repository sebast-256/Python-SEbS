def eje1():
    n1 = int (input("Ingresar un número"))
    n2 = int (input("Ingresar otro número"))
    R = n1+n2
    print("Resultado: ", R)

#eje1()

def eje2():
    arr=[]
    for i in range(4):
        arr.append(int (input("Ingresar un número: ")))
    R = sum(arr)
    print("Resultado: ", R)

#eje2()

def eje3():
    l1 = int (input("Ingresar un número: "))
    l2 = int (input("Ingresar otro número: "))
    if(l1 == l2):
        print("Eso es un cuadrado")
    else:
        S = int(l1*l2)
        print("La superficie del rectángulo es: ", S)

#eje3()

def eje4():
    l1 = float (input("Ingresar un número: "))
    S = float(l1*l1)
    print("La superficie del rectángulo es: ", S)

#eje4()

def eje5():
    h = int (input("Ingresar las horas: "))
    m = int (input("Ingresar los minutos: "))
    s = int (input("Ingresar los segundos: "))
    Sol = int (h * 60 * 60) + (m * 60) + (s)
    print("Los segundos son: ", Sol)

#eje5()

def eje6():
    b = float (input("Ingresar la base del triángulo: "))
    a = float (input("Ingresar la altura del triángulo: "))
    S = float(a*b) / 2
    print("La superficie del triángulo es: ", S)

#eje6()

def eje7():
    arr=[]
    for i in range(6):
        arr.append(int (input("Ingresar un número: ")))
    Promedio = sum(arr) / 6
    print("El promedio es: ", Promedio)
    if(Promedio <= 5):
        print("Desaprobado")
    else:
        print("Aprobado")

#eje7()

def eje8():
    n1 = int (input("Ingrese un número: "))
    n2 = float (input("Ingrese otro número: "))
    Porcentaje = float (n1 / n2) * 100
    print("El porcentaje que ", n1, "es de ", n2, "es ", Porcentaje, "%")

#eje8()

def eje9():
    fecha = int (input("Ingrese tu fecha de nacimiento en DDMMAAAA: "))
    d = int (fecha / 1000000)
    m = fecha % 1000000
    me= int (m / 10000)
    a = fecha % 10000

    print("Usted nació el: ", d, me, a)

#eje9()

def eje10():
    Exs = int (input("Ingrese notas de los exámenes parciales: "))
    Tps = int (input("Ingrese notas de los trabajos prácticos: "))
    Ex = int (input("Ingrese notas del exámen integrador: "))

    if(Exs >= 0 and Exs < 11 and Tps >= 0 and Tps < 11 and Ex >= 0 and Ex < 11):
        NotaF = (Exs * 0.3 + Tps * 0.2 + Ex * 0.5) * 10

    print("La nota final es: ", NotaF, "%")
#eje10()

def eje11():
    Vendidos = int (input("Ingrese las unidades vendidas: "))
    arr = []

    for i in range(Vendidos):
        arr.append(int(input(f"Ingrese el valor del auto {i+1}: ")))
        Precios = arr[i]*0.05

    salario = 5500 + (Vendidos * 200) + Precios
    print("Su salario mensual será de: ", salario)

eje11()