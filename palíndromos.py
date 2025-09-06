# Recibir por parametro una cadena de texto y retornar si es palindromo

text = input("Ingrese una palabra o frase: ")

#convertir el string
def palindromo(text):
    #lower es para pasar a minusculas cualquier texto que escriba
    reverse = str(text).lower().replace(' ','')
    print(reverse, reverse[::-1])
    if reverse == reverse [::-1]:
        return True
    else:
        return False

print(palindromo(text))
    