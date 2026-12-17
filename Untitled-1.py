persona = {"nombre": "Sofia", "edad": 18, "ciudad": "Bogota"}
print(persona ["nombre"])
print(persona.get("correo"))
persona["correo"]= "Sofiaa.e@gmail.com"
persona["edad"] = 20
print(persona)
persona.update({"pais": "Colombia"})
valor = persona.pop("correo", "Sofiaa.e@gmail.com")
print (persona)
ultimo = persona.popitem()
print(persona)
for clave in persona.keys():
    print("clave:", clave)
for valor in persona.values():
    print("valor:", valor)
for clave, valor in persona.items():
    print(clave,"->", valor)
'''