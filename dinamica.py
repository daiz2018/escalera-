def contar_formas_escalera(N):
    if N == 0: return 1
    elif N == 1: return 1
    elif N == 2: return 2
    
    dp = [0] * (N + 1)
    dp[0], dp[1], dp[2] = 1, 1, 2
    
    for i in range(3, N + 1):
        dp[i] = dp[i - 1] + dp[i - 2] + dp[i - 3]
    
    return dp[N]

def mostrar_formas_escalera(N):
    """Genera y muestra todas las formas posibles de subir la escalera"""
    formas = []
    
    def backtrack(pasos_actuales, escalones_restantes):
        if escalones_restantes == 0:
            formas.append(pasos_actuales.copy())
            return
        if escalones_restantes < 0:
            return
        
        for pasos in [1, 2, 3]:
            if escalones_restantes >= pasos:
                pasos_actuales.append(pasos)
                backtrack(pasos_actuales, escalones_restantes - pasos)
                pasos_actuales.pop()
    
    backtrack([], N)
    return formas

if __name__ == "__main__":
    try:
        N = int(input("Ingresa el número de escalones: "))
        if N < 0:
            print("El número debe ser no negativo.")
        else:
            resultado = contar_formas_escalera(N)
            
            if 1 <= N <= 5:
                formas = mostrar_formas_escalera(N)
                print(f"\nPara {N} escalones, hay {resultado} formas distintas de subir:")
                print("-" * 40)
                
                for i, forma in enumerate(formas, 1):
                    descripcion = " + ".join(str(paso) for paso in forma)
                    print(f"Forma {i}: {descripcion}")
                    
                print("-" * 40)
                print(f"Total: {resultado} formas distintas")
            else:
                print(f"Para {N} escalones, hay {resultado} formas distintas de subir.")
                
    except ValueError:
        print("Por favor ingresa un número válido.")