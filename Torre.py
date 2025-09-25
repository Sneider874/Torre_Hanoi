def torre_hanoi(n, origen, destino, auxiliar):
    """
    Resuelve el problema de la Torre de Hanoi usando recursividad.
    
    Parámetros:
    n: número de discos
    origen: nombre de la varilla de origen (ej: 'A')
    destino: nombre de la varilla de destino (ej: 'C')  
    auxiliar: nombre de la varilla auxiliar (ej: 'B')
    
    Retorna: lista de movimientos realizados
    """
    movimientos = []
    
    def hanoi_recursivo(discos, desde, hacia, usando):
        if discos == 1:
            # Caso base: mover un solo disco
            movimiento = f"Mover disco 1 de {desde} a {hacia}"
            movimientos.append(movimiento)
            print(movimiento)
        else:
            # Paso 1: Mover n-1 discos de origen a auxiliar
            hanoi_recursivo(discos - 1, desde, usando, hacia)
            
            # Paso 2: Mover el disco más grande de origen a destino
            movimiento = f"Mover disco {discos} de {desde} a {hacia}"
            movimientos.append(movimiento)
            print(movimiento)
            
            # Paso 3: Mover n-1 discos de auxiliar a destino
            hanoi_recursivo(discos - 1, usando, hacia, desde)
    
    print(f"\n=== Resolviendo Torre de Hanoi con {n} discos ===")
    print(f"Origen: {origen}, Destino: {destino}, Auxiliar: {auxiliar}")
    print("Movimientos:")
    
    hanoi_recursivo(n, origen, destino, auxiliar)
    
    print(f"\nTotal de movimientos: {len(movimientos)}")
    print(f"Fórmula: 2^n - 1 = 2^{n} - 1 = {2**n - 1}")
    
    return movimientos

def torre_hanoi_visual(n, mostrar_pasos=False):
    """
    Versión visual de la Torre de Hanoi que muestra el estado de las varillas.
    """
    # Inicializar las tres varillas
    varilla_a = list(range(n, 0, -1))  # [n, n-1, ..., 2, 1]
    varilla_b = []
    varilla_c = []
    
    varillas = {'A': varilla_a, 'B': varilla_b, 'C': varilla_c}
    
    def mostrar_estado():
        """Muestra el estado actual de las tres varillas"""
        print("\nEstado actual:")
        max_altura = max(len(varillas['A']), len(varillas['B']), len(varillas['C']), 1)
        
        for nivel in range(max_altura - 1, -1, -1):
            linea = ""
            for varilla in ['A', 'B', 'C']:
                if nivel < len(varillas[varilla]):
                    disco = varillas[varilla][nivel]
                    linea += f"  {disco}  "
                else:
                    linea += "  |  "
            print(linea)
        
        print(" --- " * 3)
        print("  A    B    C")
        print()
    
    def mover_disco(desde, hacia):
        """Mueve un disco de una varilla a otra"""
        if varillas[desde]:
            disco = varillas[desde].pop()
            varillas[hacia].append(disco)
            print(f"Mover disco {disco} de {desde} a {hacia}")
            if mostrar_pasos:
                mostrar_estado()
    
    def hanoi_visual(discos, desde, hacia, usando):
        """Versión recursiva que actualiza el estado visual"""
        if discos == 1:
            mover_disco(desde, hacia)
        else:
            hanoi_visual(discos - 1, desde, usando, hacia)
            mover_disco(desde, hacia)
            hanoi_visual(discos - 1, usando, hacia, desde)
    
    print(f"\n=== Torre de Hanoi Visual - {n} discos ===")
    print("Estado inicial:")
    mostrar_estado()
    
    hanoi_visual(n, 'A', 'C', 'B')
    
    print("Estado final:")
    mostrar_estado()
    
    return varillas

def analisis_complejidad(max_discos=10):
    """
    Analiza la complejidad del algoritmo Torre de Hanoi
    """
    print("=== Análisis de Complejidad - Torre de Hanoi ===")
    print("Complejidad temporal: O(2^n)")
    print("Complejidad espacial: O(n) - por la recursión")
    print()
    print("Número de movimientos para diferentes cantidades de discos:")
    print("Discos | Movimientos | Fórmula 2^n - 1")
    print("-------|-------------|----------------")
    
    for n in range(1, max_discos + 1):
        movimientos = 2**n - 1
        print(f"  {n:2d}   |    {movimientos:4d}     |      {movimientos}")

# Ejemplos de uso
if __name__ == "__main__":
    # Ejemplo 1: Torre de Hanoi básica con 3 discos
    print("EJEMPLO 1: Torres de Hanoi con 3 discos")
    torre_hanoi(3, 'A', 'C', 'B')
    
    print("\n" + "="*50)
    
    # Ejemplo 2: Versión visual con 4 discos
    print("\nEJEMPLO 2: Torre de Hanoi visual con 4 discos")
    torre_hanoi_visual(4, mostrar_pasos=False)
    
    print("\n" + "="*50)
    
    # Ejemplo 3: Análisis de complejidad
    print("\nEJEMPLO 3: Análisis de complejidad")
    analisis_complejidad(8)
    
    print("\n" + "="*50)
    
    # Ejemplo 4: Demostración paso a paso con 2 discos
    print("\nEJEMPLO 4: Demostración detallada con 2 discos")
    torre_hanoi_visual(2, mostrar_pasos=True)