# EJ9_SLTM

# Solucion 1
#SLTM
cesta = input('Introduce los productos de la cesta de la compra separados por comas: ')
print("Solucion 1")
print(cesta.replace(',','\n'))

# Solucion 2
# SLTM
cesta = input('Introduce los productos de la cesta de la compra separados por comas: ')
print("Solucion 2")
print('\n'.join(cesta.split(',')))