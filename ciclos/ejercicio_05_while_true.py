# Algoritmo que pida caracteres e imprima 'VOCAL' si son vocales y 'NO VOCAL' 
# en caso contrario, el programa termina cuando se introduce un espacio.

while True:
	character = input('Escribe una letra (" " para salir): ')

	if character == ' ':
		break
	
	if len(character) == 1:
		if character.upper() == 'A' \
			or character.upper() == 'E' \
			or character.upper() == 'I' \
			or character.upper() == 'O' \
			or character.upper() == 'U':
			print('Vocal')
		else:
			print('No Vocal')


