import time
import concurrent.futures

N = 20 # Número de Fibonacci a calcular
def fibonacci(n):
 if n <= 1:
    return n
 return fibonacci(n - 1) + fibonacci(n - 2)

def calcular_fibonacci_paralelo(n_elementos, executor_type):
    inicio = time.time()
    resultados = [0] * n_elementos

    with executor_type() as executor:
                #acá se puede paralelizar xq cada llamada a fibonacci es independiente de las demás
                futures = {}
                for i in range(n_elementos):
                 future = executor.submit(fibonacci, i)
                 futures[future] = i


                #no se paraleliza el for porque se necesita esperar a que cada future termine para poder guardar el resultado en la posición correcta del arreglo resultados
                for future in concurrent.futures.as_completed(futures):
                    indice = futures[future]
                    resultados[indice] = future.result()
    

    fin = time.time()
    tiempo_ejecucion = fin - inicio

    print(f"Fibonacci ({n_elementos}): {resultados}")
    print(f"Tiempo de ejecución: {tiempo_ejecucion:.4f} segundos")

if __name__ == "__main__":
 calcular_fibonacci_paralelo(N, concurrent.futures.ProcessPoolExecutor) #Lo cambié a ProcessPoolExecutor para aprovechar múltiples núcleos de CPU