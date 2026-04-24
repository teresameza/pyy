frutas=["manzana","pera","uva","melon"]
cadena= "soy tere"
numeros=[2,5,6]
#evitando que se coma la sentencia "manzana"
for fruta in frutas:
    if fruta =='manzana':
      continue
    print(f'me voy a comer una {fruta}')
    
    
#evitar que el bucle siga iterando con break

for fruta in frutas:
    print(f"la fruta fav es {fruta}")
    if fruta=='pera':
        break
print("el bucle se termino")

#recorrer una cadena de texto
for letra in cadena:
    print(letra)

#for en una sola linea de codigo
numeros_duplicados=[x*2 for x in numeros]
print(numeros_duplicados)