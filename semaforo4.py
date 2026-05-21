import multiprocessing
import time
import random

semPista = None
semEquipes = None

def init(pista, equipes):
    global semPista, semEquipes
    semPista = pista
    semEquipes = equipes

def piloto(info):
    global semPista, semEquipes
    
    idCarro, idEquipe = info
    
    print(f"Carro #{idCarro} (Equipe {idEquipe}) aguardando .")

    with semEquipes[idEquipe]:
        with semPista:
            print(f" carro #{idCarro} (Equipe {idEquipe}) entrou na pista.")
            for volta in range(1, 4):
                tempoVolta = random.uniform(60, 80)
                time.sleep(tempoVolta / 50) 
                print(f"carro #{idCarro} (Equipe {idEquipe}) completou a Volta {volta} em {tempoVolta:.3f}s")
                
            print(f" carro #{idCarro} (Equipe {idEquipe}) saiu da pista.")

def main():
    carros = []
    idCarro = 1
    for idEquipe in range(7):
        carros.append((idCarro, idEquipe))
        idCarro += 1
        carros.append((idCarro, idEquipe))
        idCarro += 1

    with multiprocessing.Manager() as manager:
        pistaSem = manager.Semaphore(5)
        equipesSem = [manager.Semaphore(1) for _ in range(7)]
        
        with multiprocessing.Pool(processes=14, initializer=init, initargs=(pistaSem, equipesSem)) as pool:
            pool.map(piloto, carros)

if __name__ == '__main__':
    main()