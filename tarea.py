# La recursividad es como delegar una tarea a un clon tuyo
# que se enfrenta a un problema más pequeño.
def suma_digitos(n):
    # CASO BASE: La condición para detenernos.
    # Si el número es de un solo dígito (menor a 10), ese es el resultado.
    if n < 10:
        return n
    # PASO RECURSIVO: Si el número es más grande.
    else:
        # 1. Obtenemos el último dígito (ej: de 145, obtenemos 5)
        ultimo_digito = n % 10
        
        # 2. Obtenemos el resto del número (ej: de 145, obtenemos 14)
        resto_del_numero = n // 10
        
        # 3. Sumamos nuestro dígito al resultado de llamar a la misma
        #    función con el problema más pequeño.
        return ultimo_digito + suma_digitos(resto_del_numero)

# --- Explicación Visual del Proceso ---
print(" SUMA DE DÍGITOS - EXPLICACIÓN RECURSIVA ")
print("=" * 45)

num_ejemplo = 145
print(f"\n Analicemos el número {num_ejemplo} paso a paso:")
print(f"1. suma_digitos({num_ejemplo}) dice: 'Me quedo con el {num_ejemplo % 10} y le pregunto a suma_digitos({num_ejemplo // 10})'")
print(f"2.  ↳ suma_digitos(14) dice: 'Me quedo con el {14 % 10} y le pregunto a suma_digitos({14 // 10})'")
print(f"3.      ↳ suma_digitos(1) dice: 'Soy menor que 10, así que devuelvo 1'")
print(f"4.  ↳ suma_digitos(14) recibe el 1 y calcula: 4 + 1 = 5. Devuelve 5.")
print(f"5. suma_digitos(145) recibe el 5 y calcula: 5 + 5 = 10. Devuelve 10.")
print(f"\nResultado final para {num_ejemplo}: {suma_digitos(num_ejemplo)}")


# --- Pruebas con otros números ---
print("\n" + " RESULTADOS CON OTROS NÚMEROS:")
print("-" * 30)
numeros = [145, 4567, 9, 100, 25, 999]
for num in numeros:
    # La f-string formateada ayuda a alinear los números para que se vea más ordenado
    print(f"• La suma de los dígitos de {num:>4} es {suma_digitos(num):>2}")

print("\n" + "=" * 45)
print("¡Proceso completado!")