import multiprocessing
import time
import random

posCheg = None
semaforo = None

def init(cheg, s):
    global posCheg, semaforo
    posCheg = cheg
    semaforo = s

def pessoa(id):
    global posCheg, semaforo
    
    distTotal = 200
    distPercorrida = 0
    
    while distPercorrida < distTotal:
        velocidade = random.uniform(4, 6)
        distPercorrida += velocidade
        if distPercorrida > distTotal:
            distPercorrida = distTotal
        
        time.sleep(0.5)
        print(f"Pessoa #{id} caminhou {distPercorrida:.2f}m.")
        
    print(f"Pessoa #{id} chegou à porta!")
   
    with semaforo:
        tempoPorta = random.uniform(1, 2) 
        print(f"pessoa #{id} está abrindo e cruzando a porta (levou {tempoPorta:.2f}s)")
        time.sleep(tempoPorta)
        
        with posCheg.get_lock():
            posCheg.value += 1
            ordem = posCheg.value
            
        print(f"pessoa #{id} cruzou a porta. Foi a {ordem}ª a passar.")

def main():
    params = list(range(1, 5)) 
    
    chegada = multiprocessing.Value('i', 0)
    
    with multiprocessing.Manager() as manager:
        sem = manager.Semaphore(1) 
        
        with multiprocessing.Pool(processes=4, initializer=init, initargs=(chegada, sem)) as pool:
            pool.map(pessoa, params)

if __name__ == '__main__':
    main()