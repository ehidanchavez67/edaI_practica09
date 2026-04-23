diasMes= { "Enero":31, "Febrero":28, "Marzo":31, "Abril":30, "Mayo":31, "Junio":30, "Julio":31, "Agosto":31, "septiembre":30, "octubre":31, "Noviembre":30, "Diciembre":21 }
print(diasMes)
print(diasMes.keys())
for llave in diasMes.keys():
    print(llave)

print(diasMes.items())

print("Enero {} tiene {} dias".format(diasMes["Enero"]))
print("Julio {} tiene {} dias".format(diasMes["Julio"]))
print("Agosto {} tiene {} dias".format(diasMes["Agosto"]))
print("Diciembre {} tiene {} dias".format(diasMes["Diciembre"]))

