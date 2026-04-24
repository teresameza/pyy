animales= ["perro","gato","caballo","pajaro"]
numeros=[1,2,3,4]


#recorrer lista animales 
for animal in animales:
  print(f'los animales son: {animal}')
  
  #recrrer la lista numero y multilplicar *2
for num in numeros:
    resultado =num*2
    print(resultado)
    
    #recorriendo dos listas del mismo tamano al mismo tiempo
    
for num,animal in zip (numeros,animales):
    print(f"recrriendo lista1:{num}")
    print(f"recorriedo lista2:{animal}")
    
#forma de recorrer una lista con su indice 
for num in enumerate (numeros):
    indice= num[0]
    valor=num[1]
    print(f"el indice es:{indice} y el valor es:{valor}")
    
 # for con else 
for num in numeros:
  print(f"ejecutando el bucle{num}")
else:
    print("el bucle  termino")

# for evitar que el bucle se siga ejecutando
for num in numeros:
 print(f"el numero es{num}")
 break
        
    
    
    
    
    
    
