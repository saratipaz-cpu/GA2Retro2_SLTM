# EJ7_SLTM

# VAriables
#SLTM
precio = input("Introduce el precio del producto con dos decimales: ")

# Imprimir
# SLTM
print(precio[:precio.find('.')], 'quetzales y ', precio[precio.find('')+1:], 'centimos')