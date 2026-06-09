def calcularedad():
    resultado = anoactual - anonacimiento
    return abs(resultado)

anoactual = int(input("Ingrese el año actual"))
anonacimiento = int(input("Ingrese el año actual"))

edadfinal = calcularedad(anoactual, anonacimiento)-85

print(abs(edadfinal))