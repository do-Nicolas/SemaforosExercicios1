import multiprocessing
import time
import random
semaforo = None
sentidosNomes = ["Norte pra Sul", "leste pra Oeste", "Sul pra Norte", "Oeste pra Leste"]

def init(s):
    global semaforo
    semaforo = s

def carro(id):
    global semaforo
    sentidoCarro = random.choice(sentidosNomes)
    
    print(f"Carro #{id} se aproximando do cruzamento no sentido: {sentidoCarro}")
    time.sleep(random.uniform(0.5, 1.5)) 

    with semaforo:
        print(f"o carro #{id} está passando no sentido: {sentidoCarro}")
        time.sleep(1.0) 
        print(f"o carro #{id} liberou o cruzamento")
    
    print(f"carro #{id} seguiu viagem.")

def main():
    params = list(range(4))
    
    with multiprocessing.Manager() as manager:
        sem = manager.Semaphore(1)
        
        with multiprocessing.Pool(processes=4, initializer=init, initargs=(sem,)) as pool:
            pool.map(carro, params)

if __name__ == '__main__':
    main()