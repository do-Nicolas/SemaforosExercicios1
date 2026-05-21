import multiprocessing
import time
import random

posCheg = None
lockPodio = None

def init(cheg, lock):
    global posCheg, lockPodio
    posCheg = cheg
    lockPodio = lock

def sapo(id):
    global posCheg, lockPodio
    
    distTotal = 50 
    distPercorrida = 0
    
    while distPercorrida < distTotal:
        salto = random.randint(1, 5)
        distPercorrida += salto
        if distPercorrida > distTotal:
            distPercorrida = distTotal
            
        print(f"o sapo #{id} deu um salto de {salto}cm e já percorreu {distPercorrida}cm.")
        time.sleep(random.uniform(0.1, 0.3)) 
        
    with lockPodio:
        posCheg.value += 1
        colocacao = posCheg.value
        
    print(f"o sapo #{id} chegou. Posição: {colocacao}º lugar")

def main():
    params = list(range(1, 6))
    chegada = multiprocessing.Value('i', 0)
    
    with multiprocessing.Manager() as manager:
        lock = manager.Lock()
        
        with multiprocessing.Pool(processes=5, initializer=init, initargs=(chegada, lock)) as pool:
            pool.map(sapo, params)

if __name__ == '__main__':
    main()