import os
import tensorflow as tf
#creiamo delle scorciatoie per importare layers e models, in modo da non avere problemi con l'accesso di vs code ai pacchetti sintattici
layers = tf.keras.layers
models = tf.keras.models

n_filtri = 32

tipo_modello = models.Sequential()


#si impostano le immagini di input in formato accessibile alla ai, quindi dividendo per 255 per rendere i valori 
#tra 0 e 1. input_shape dice le dimensioni della finestra, (altezza e larghezza) ossia la dimensione della tupla
#dei colori
tipo_modello.add(layers.Rescaling(1. / 255, input_shape = (128, 128, 3)))

for i in range(0, 3):

    #definiamo il tipo di rete neurale, mettendo il numero di filtri, la dimensione, che scandaglia la finestra 
    #calcolando la presenza di tracce. activation relu normalizza, ossia se il risultato è un numero negativo 
    #restituisce zero, intendendo che non si trova nulla, mentre altrimenti se è un numero positivo non lo modifica 
    tipo_modello.add(layers.Conv2D(n_filtri, (3, 3), activation='relu'))

    #questa funzione divide i quadrati 3 x 3 in quadratini 2 x 2, e prende di quetsi 4 pixel solo quello con il valore
    #maggiore, per risparmiare memoria RAM, e in questo modo dimezza la dimensione dell'immagine
    tipo_modello.add(layers.MaxPooling2D((2, 2)))

    n_filtri = n_filtri * 2

#la funzione flatten cambia la forma dei dati, da griglia a vettore, preparandoli per il comando successivo
tipo_modello.add(layers.Flatten())

#definiamo il numero di neuroni, 64, e rimettiamo la funzione relu per normalizzare i dati
tipo_modello.add(layers.Dense(64, activation='relu'))

#il 4 è il numero di classi di scelta, nel nostro caso le particelle, la softmax invece trasforma i calcoli generati
# in percentuali di probabilità       
tipo_modello.add(layers.Dense(4, activation='softmax'))

#impostiamo la compilazione
tipo_modello.compile(
    #adam è l'algoritmo standard che misura l'errore, e lo corregge, usando il gradiente, per cambiare la "direzione"
    #mentre usa un sistema adattivo per regolare la grandezza delle correzioni
    optimizer='adam',
    #valuta la grandezza dell'errore
    loss='sparse_categorical_crossentropy',
    #mostra l'apprendimento della rete, sotto forma di percentuali
    metrics=['accuracy']
)


cartella_dati = "particelle_simulazione"
dati_addestramento = tf.keras.utils.image_dataset_from_directory(
    #scegliamo la cartella dove si trovano le immagini di addestramento
    cartella_dati,
    #dividiamo il dataset, tra test e studio
    validation_split=0.2,    
    subset="training",
    seed=123,
    image_size=(128, 128),
    batch_size=32
)

dati_validazione = tf.keras.utils.image_dataset_from_directory(
    cartella_dati,
    validation_split=0.2,
    subset="validation",  # Questo dice a TF di prendere il restante 20% per i test
    seed=123,
    image_size=(128, 128),
    #serve per suddividere le foto in comparti, per mandarle alla scheda video senza saturarla immediatamente
    batch_size=32
)

storia_addestramento = tipo_modello.fit(
    dati_addestramento,
    validation_data=dati_validazione,
    epochs=10
)

tipo_modello.save("modello_camera_nebbia.keras")
print("Modello salvato con successo sul Desktop!")

