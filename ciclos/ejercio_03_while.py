# Definir num Como Entero;
# Definir suma,cont como Entero;
# Definir media Como Real;

suma = 0
cont = 0;

# Con el mientras si el primer número es 0 no va a entrar en el bucle
print("Número (0 para salir):")
num = int(input())
while num != 0:
	suma = suma + num
	cont = cont + 1
	print("Número (0 para salir):")
	num = int(input())
	
# Si cont=0 no puedo realizar la división
if cont > 0:
	media = suma / cont
else:
	media = 0

print("Suma:", suma)
print("Media:", media)
