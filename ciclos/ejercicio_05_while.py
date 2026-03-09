# Algoritmo que pida caracteres e imprima 'VOCAL' si son vocales y 'NO VOCAL' 
# en caso contrario, el programa termina cuando se introduce un espacio.

character = input('Escribe una letra (" " para salir): ')

while character != " ":
	if len(character) == 1:
		if character.upper() == 'A' \
			or character.upper() == 'E' \
			or character.upper() == 'I' \
			or character.upper() == 'O' \
			or character.upper() == 'U':
			print('Vocal')
		else:
			print('No Vocal')

	character = input('Escribe una letra (" " para salir): ')
