#creando una lista (se pueden modificar) 
lista=["tere","soy tere",20,True]
#creando una tupla (no se pueden modificar)
tupla=("tere","soy tere",20,True)
# estp es valido
lista[3]= "verde"
# esto  no es valido las duplas mo se pueden modificar
#tupla[3]= "verde"
print(lista)
#creando un conjuto (set) ( no se puede aceder a los elementos por su indice y no almacenan datos duplicados)
conjunto={"tere","soy tere",20,True}
print (conjunto)
# creando un diccionario
diccionario={
    'nombre': "teresa",
    'canal': "soy tere",
    'edad': 20,
    'esta_emocionado': True,
    'dato_duplicado': "soy tere"
}
print(diccionario['edad']+2)

#en programacion en el diccionario la estructura es 'nombre' es key :"soy tere"  es value y sepramos con comas 