from collections import namedtuple
planeta = namedtuple('planeta', ['nombre', 'numero'])
Mercurio = planeta('Mercurio',1)
Venus = planeta('venus', 2)
Tierra = planeta('Tierra', 3)
Marte = planeta('Marte', 4)

print(Mercurio.nombre)
print(Tierra.nombre)

print("Campos de la tupla: {}".format(Tierra._fields))


#Manual de practicas 121-123 // Tarea: Responder 
