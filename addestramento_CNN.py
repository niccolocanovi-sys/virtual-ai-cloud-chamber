import pygame
import random
import time
import math
import matplotlib.pyplot as plt
import tensorflow as tf
import numpy as np
import platform

percorso_ai = r"C:\Users\Niccolò\Documents\GitHub\virtual-ai-cloud-chamber\cloud_chamber_model_v3.0.keras"
#carica in memoria la rete pre-addestrata
#cervello_ai = tf.keras.models.load_model(percorso_ai)

intensita_campo_magnetico = 0.05
#caratteristiche delle particelle: 0 carica ; 1 massa relativa
alfa = [2, 7300]
elettrone = [-1, 1]
positrone = [1, 1]
muone = [-1, 200]

#inseriamo un parametro casuale che inserisce un rumore di fondo (prendiamo un range che crei una percentuale 
#visibile di rumore, senza sovraccaricare la rete)
par_rumore = random.randint(1000, 2000)

#corrisponde alla x nel grafico matplotlib
tipo_particella = ["elettrone", "muone", "alfa", "positrone"]
#corrisponde alla y nel grafico matplotlib
frequenza = [0, 0, 0, 0]

#viene usato nella funzione del cerca nome
salvataggio_indice = 0

n_particelle_generate = 0
particelle_indovinate = 0

os_corrente = platform.system()

schermo_x = 800
schermo_y = 600

lato_riquadro = 600

def finestra_windows():
    
    #prendiamo il codice hwnd (indica quale finestra si sta usando) e lo usiamo per ingrandire la finestra, usando il
    #comando di windows di ingrandimento della finestra, codifcato con il 3
    hwnd = pygame.display.get_wm_info()['window']
    #ctypes.windll.user32.ShowWindow(hwnd, 3)

    #forziamo l'os a vedere l'aggiornamento, per evitare che il comando precedente non venga eseguito, 5 volte velocemente 
    #per intercettarlo
    for l in range(0, 5):
        pygame.event.pump()
        pygame.display.flip()
    
'''
def analisi():
    pygame.image.save(schermo, "scia_temporanea.png")

    #riadattiamo la foto nella griglia 256 x 256 (nel secondo addestramento, nel primo si usavano 128 x 128)
    img = tf.keras.utils.load_img("scia_temporanea.png", target_size=(256, 256))
    #trasformiamo la griglia in un array, per passarla all'ai
    img_array = tf.keras.utils.img_to_array(img)
    #dividiamo la somministrazione delle foto in batch
    img_array = tf.expand_dims(img_array, 0)
    #diciamo all'ai di analizzare l'immagine
    predizione = cervello_ai.predict(img_array)
    #la funzione predict() restituisce un array numpy, con altri array all'interno, contenenti le informazioni di output
    #dei singoli batch, in questo caso essendo stata analizzata una singola foto, usiamo l'indice 0
    risultati = predizione[0] * 100
    #usando numpy usiamo questa funzione per trovare l'indice della lista particelle più alto, corrispondente alla 
    #percentuale di risultato maggiore, ossia quello che l'ai ritiene vero
    massimo_risultato = np.argmax(predizione[0])

    if massimo_risultato == 0:
        #stampa a schermo
        testo = "particella generata: elettrone"

    elif massimo_risultato == 1:
        testo = "particella generata: muone"

    elif massimo_risultato == 2:
        testo = "particella generata: alfa"

    elif massimo_risultato == 3:
        testo = "particella generata: positrone"

    return testo
'''

def cerca_particella(nome):
    for i in range(0, len(tipo_particella)):
        if nome == tipo_particella[i]:
            global salvataggio_indice 
            salvataggio_indice = i



def disegna_rumore(par_rumore):
    #prendiamo con size le dimensioni della matrice numpy, rispettivamente righe e colonne
    punti = np.random.randint(0, [schermo_x, schermo_y], size=(par_rumore, 2))
    pixel = pygame.surfarray.pixels3d(schermo)
    #facciamo lo slicing di questa matrice, assegnando ad ogni valore di riga il suo corrispondente di colonna
    pixel[punti[:, 0], punti[:, 1]] = (255, 255, 255)
    del pixel


    

def genera_alfa(par_rumore):
    
    ipotenusa = 5
    inizio_x = random.randint(int(schermo_x * 0.1), int(schermo_x * 0.9))
    inizio_y = random.randint(int(schermo_y * 0.1), int(schermo_y * 0.9))
    angolo = math.radians(random.uniform(0, 360))

    lista_inizio = []
    lista_inizio.append(inizio_x)
    lista_inizio.append(inizio_y)

    dx = math.cos(angolo) * ipotenusa
    dy = math.sin(angolo) * ipotenusa


    #prendiamo un range di percentuale direttamente dallo schermo, in modo da avere una immagine abbastanza 
    #proporzionata
    lunghezza_scia = random.randint(int(schermo_y * 0.14), int(schermo_y * 0.18))
    par = lunghezza_scia // ipotenusa

    spessore = int(schermo_y * 0.007)

    for i in range(0, par):  
        vecchio_x = inizio_x #punto di partenza x
        vecchio_y = inizio_y #punto di partenza y

        inizio_x = inizio_x + dx #punto di arrivo x
        inizio_y = inizio_y + dy #punto di arrivo y

        pygame.draw.line(schermo, (255, 255, 255), (vecchio_x, vecchio_y), (inizio_x, inizio_y), spessore) 
    disegna_rumore(par_rumore)
    riquadro_particella(lista_inizio)
    return "alfa", lista_inizio       
          
    
    
def genera_muone(par_rumore):

    ipotenusa = 5
    inizio_x = random.randint(50, 1000)
    inizio_y = 0

    lista_inizio = []
    lista_inizio.append(inizio_x)
    lista_inizio.append(inizio_y)

    angolo = random.randint(45, 135)
    if angolo == 90:
        #decidiamo casualmente se l'angolo va approssimato a 89 o 91 gradi per evitare il 90 gradi, che con la tangente
        #manderebbe in errore il programma
        s = random.randint(0, 1)
        if s == 0:
            angolo = 89
        else:
            angolo = 91

    angolo = math.radians(angolo)
    tangente_angolo = math.tan(angolo)
        
    dx = math.cos(angolo) * ipotenusa
    dy = math.sin(angolo) * ipotenusa

    
    #applichiamo il teorema di pitagora, usando la tangente per trovare il cateto adiacente
    lunghezza_scia = math.sqrt((schermo_y ** 2) + (schermo_y / tangente_angolo) ** 2)
    par = int(lunghezza_scia // ipotenusa)

    for i in range(0, par):  
        vecchio_x = inizio_x #punto di partenza x
        vecchio_y = inizio_y #punto di partenza y

        inizio_x = inizio_x + dx #punto di arrivo x
        inizio_y = inizio_y + dy #punto di arrivo y

        
        pygame.draw.line(schermo, (255, 255, 255), (vecchio_x, vecchio_y), (inizio_x, inizio_y), 1)
    disegna_rumore(par_rumore)
    riquadro_particella(lista_inizio)
    return "muone", lista_inizio
 
#in questa funzione vengono generati i positroni e gli elettroni
def genera_particella_carica(par_rumore, seconda_estrazione):

    colore_scia = 100

    #prendiamo un fattore di scala che possa proporzionare l'immagine
    scala = schermo_y / 700.0

    
    lunghezza_passo = 5
    #aggiungiamo il relativismo della finestra alle estrazioni in modo che rientrino nell'area centrale dello schermo
    lunghezza_scia = random.randint(int(800 * scala), int(1200 * scala))
    inizio_x = random.randint(int(schermo_x * 0.20), int(schermo_x * 0.80))
    inizio_y = random.randint(int(schermo_y * 0.20), int(schermo_y * 0.80))
    velocità = random.uniform(4, 8)
    angolo = math.radians(random.uniform(0, 360))

    if seconda_estrazione == 0:
        #definiamo il nome della particella in modo da far procedere il conteggio a fine ciclo di gioco
        selezione_elettrone_positrone = "elettrone"
    elif seconda_estrazione == 1:
        #definiamo il nome della particella in modo da far procedere il conteggio a fine ciclo di gioco
        selezione_elettrone_positrone = "positrone"

    #la variabile par serve per impostare il numero di cicli che il for deve fare
    par = int(lunghezza_scia // lunghezza_passo)

    


    for i in range(0, par):

        vecchio_x = inizio_x
        vecchio_y = inizio_y

        dx = math.cos(angolo) * lunghezza_passo
        dy = math.sin(angolo) * lunghezza_passo

        inizio_x = vecchio_x + dx
        inizio_y = vecchio_y + dy


        velocità = velocità * 0.995

        if seconda_estrazione == 0:
            #viene generato un elettrone in caso di 0 alla seconda estrazione
            raggio_curvatura = (elettrone[1] * velocità) / (intensita_campo_magnetico * abs(elettrone[0])) * scala
            deviazione_passo = lunghezza_passo / raggio_curvatura
            angolo = angolo + deviazione_passo
        elif seconda_estrazione == 1:
            #viene generato un positrone in caso di 1 alla seconda generazione
            raggio_curvatura = (positrone[1] * velocità) / (intensita_campo_magnetico * abs(positrone[0])) * scala
            #troviamo l'angolo che viene sottratto per simulare la perdita di velocità, cderivando da questa formula
            #theta = arco / raggio in cui ipotenusa è l'arco, raggio curvatura il raggio e deviazione passo theta
            deviazione_passo = lunghezza_passo / raggio_curvatura
            angolo = angolo - deviazione_passo

        lista_inizio = []
        lista_inizio.append(inizio_x)
        lista_inizio.append(inizio_y)
        
        if colore_scia < 255: 
            pygame.draw.line(schermo, (colore_scia, colore_scia, colore_scia), (vecchio_x, vecchio_y), (inizio_x, inizio_y), 1)
            colore_scia = colore_scia + 1
        else:
            colore_scia = colore_scia
            pygame.draw.line(schermo, (colore_scia, colore_scia, colore_scia), (vecchio_x, vecchio_y), (inizio_x, inizio_y), 1)
    
    disegna_rumore(par_rumore)
    riquadro_particella(lista_inizio)
    return selezione_elettrone_positrone, lista_inizio

def riquadro_particella(lista_inizio):
    riquadro = pygame.Rect(0, 0, lato_riquadro, lato_riquadro)
    riquadro.center = (lista_inizio[0], lista_inizio[1])
    riquadro.clamp_ip(schermo.get_rect())
    #pygame.draw.rect(schermo, (255, 255, 255), riquadro, 3)
    rett_riquadro = schermo.subsurface(riquadro)

    return rett_riquadro
    





'''
#serve per compattare il ciclo di gioco, prendendo le funzioni dalla lista in base alla selezione, dato che 
#sono "sincronizzati" gli indici: è dichiarata qui per evitare problemi di funzione non definita
lista_funzioni = [genera_alfa, genera_muone, genera_particella_carica]


if os_corrente == "Windows": 
    import ctypes

    #impediamo a windows di ricalibrare la dimensione della finestra
    ctypes.windll.user32.SetProcessDPIAware()
'''

pygame.init()

if os_corrente == "Windows": 
    schermo = pygame.display.set_mode((schermo_x, schermo_y), pygame.RESIZABLE)
    finestra_windows()

else:
    info_schermo = pygame.display.Info()
    schermo_x = int(info_schermo.current_w)
    schermo_y = int(info_schermo.current_h)
    schermo = pygame.display.set_mode((schermo_x, schermo_y), pygame.RESIZABLE)

pygame.display.set_caption("simulazione camera a nebbia")

#prendiamo le dimensioni dello schermo ingrandito
schermo_x, schermo_y = schermo.get_size()

testo_x = int(schermo_x * 0.70)
testo_y = int(schermo_y * 0.92)

fps = pygame.time.Clock()

#impostiamo il font che dovrà utilizzare pygame
font = pygame.font.SysFont('Arial', 64)
foto_per_part = 1200
for i in range(0, foto_per_part):
    schermo.fill((0, 0, 0))
    _, lista_inizio = genera_alfa(par_rumore)
    rett_riquadro = riquadro_particella(lista_inizio)
    pygame.image.save(rett_riquadro, rf"C:\Users\Niccolò\Documents\GitHub\virtual-ai-cloud-chamber\particelle_simulazione\p_alfa\traccia_{i}.png")
    pygame.event.pump()
for j in range(0, foto_per_part):
    schermo.fill((0, 0, 0))
    _, lista_inizio = genera_muone(par_rumore)
    rett_riquadro = riquadro_particella(lista_inizio)
    pygame.image.save(rett_riquadro, rf"C:\Users\Niccolò\Documents\GitHub\virtual-ai-cloud-chamber\particelle_simulazione\muone\traccia_{j}.png")
    pygame.event.pump()
for l in range(0, foto_per_part):
    schermo.fill((0, 0, 0))
    seconda_estrazione = 0 
    _, lista_inizio = genera_particella_carica(par_rumore, seconda_estrazione)
    rett_riquadro = riquadro_particella(lista_inizio)
    pygame.image.save(rett_riquadro, rf"C:\Users\Niccolò\Documents\GitHub\virtual-ai-cloud-chamber\particelle_simulazione\elettrone\traccia_{l}.png")
    pygame.event.pump()
for k in range(0, foto_per_part):
    schermo.fill((0, 0, 0))
    seconda_estrazione = 1 
    _, lista_inizio = genera_particella_carica(par_rumore, seconda_estrazione)
    rett_riquadro = riquadro_particella(lista_inizio)
    pygame.image.save(rett_riquadro, rf"C:\Users\Niccolò\Documents\GitHub\virtual-ai-cloud-chamber\particelle_simulazione\positrone\traccia_{k}.png")
    pygame.event.pump()


'''
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
       
        elif event.type == pygame.KEYDOWN:        
    
            if event.key ==pygame.K_SPACE:
                selezione = random.randint(0, 2)

                n_particelle_generate = n_particelle_generate + 1

                #con questo comando ottimizziamo il codice, in modo da eseguire la funzione prendendola da una lista,
                #evitando di scrivere tanti blocchi di if uguali quante sono le particelle che il programma può generare
                nome, _ = lista_funzioni[selezione](par_rumore)#le parentesi alla fine dicono di eseguire la funzione trovata, mentre il trattino basso dice di ignorare la seconda variabile che la funzione ritorna
                cerca_particella(nome)
                frequenza[salvataggio_indice] = frequenza[salvataggio_indice] + 1
                testo_da_stampare = analisi()
                text_surface = font.render(testo_da_stampare, True, (255, 255, 255))
                #serve per stampare sullo schermo una figura, un testo....
                schermo.blit(text_surface, (testo_x, testo_y))
                pygame.display.flip()  

                if nome in testo_da_stampare:
                    particelle_indovinate = particelle_indovinate + 1

                time.sleep(2)
                #inseriamo la funzione pump per tenere la finestra attiva con il  sistema operativo 
                pygame.event.pump()
                schermo.fill((0, 0, 0))


    pygame.display.flip()
    fps.tick(60)

particelle_sbagliate = n_particelle_generate -  particelle_indovinate 

if particelle_sbagliate == 0: 
    perc_sbagliate = 0.0
else:
    perc_sbagliate =  round((particelle_sbagliate / n_particelle_generate) * 100, 2)    



plt.bar(tipo_particella, frequenza, color='skyblue', edgecolor='blue')
plt.title("dati simulazione camera a nebbia")
plt.xlabel("tipo particella")
plt.ylabel("frequenza (perc_sbagliate delle preivisioni: " + str(perc_sbagliate) + ")")
plt.show()
'''
pygame.quit()