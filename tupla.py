diasMes= (31,28,31,30,31,30,31,31,30,31,30,21) #Tupla con () estas son inmutables, no pueden cambiar
print(diasMes)
print("Enero tiene {} dias".format(diasMes[0]))
print("Febrero tiene {} dias".format(diasMes[1]))
print("Marzo tiene {} dias".format(diasMes[2]))
print("Abril tiene {} dias".format(diasMes[3]))
print("Mayo tiene {} dias".format(diasMes[4]))
print("Junio tiene {} dias".format(diasMes[5]))

#diasMes[0] = 28
#print("January tiene {} dias".format(diasMes[0]))
#diasMes.insert(1,2) #diasMes[1]= 2 // Modifica elementos de la lista
#print("Febrero tiene {} dias".format(diasMes[1]))

diasMes.extend([2,34,400]) #Agrega mas elementos a la lista .extend
print(diasMes)


