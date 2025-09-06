def fib(n):
    #números de inicio
    a=0
    b=1
    if n==b:
        print(a)
    elif n<a:
        print("Ingresa un número válido ")
    else:
        print(a)
        print(b)
    for i in range(2,n):
        f=0
        f=a+b
        a=b #guardar en variable
        b=f
        if f<2000:
            print(f)
user_input = int(input("Ingresa un valor: "))
n=user_input
fib(n)
