import os
import tensorflow as tf
import datetime
#creiamo delle scorciatoie per importare layers e models, in modo da non avere problemi con l'accesso di vs code ai pacchetti sintattici
layers = tf.keras.layers
models = tf.keras.models

n_filtri = 32

data_augmentation = tf.keras.Sequential([
    tf.keras.layers.RandomRotation(factor = 0.15, fill_mode = 'constant')

])

tipo_modello = models.Sequential()

tipo_modello.add(layers.Input(shape = (256, 256, 3)))
tipo_modello.add(data_augmentation)
#si impostano le immagini di input in formato accessibile alla ai, quindi dividendo per 255 per rendere i valori 
#tra 0 e 1. input_shape dice le dimensioni della finestra, (altezza e larghezza) ossia la dimensione della tupla
#dei colori
tipo_modello.add(layers.Rescaling(1. / 255, input_shape = (256, 256, 3)))

for i in range(0, 4):

    if i == 0:

        #definiamo il tipo di rete neurale, mettendo il numero di filtri, la dimensione, che scandaglia la finestra 
        #calcolando la presenza di tracce. activation relu normalizza, ossia se il risultato è un numero negativo 
        #restituisce zero, intendendo che non si trova nulla, mentre altrimenti se è un numero positivo non lo modifica 
        tipo_modello.add(layers.Conv2D(n_filtri, (5, 5), activation='relu'))
    else: 

        tipo_modello.add(layers.Conv2D(n_filtri, (3, 3), activation='relu'))
    
    #questa funzione divide i quadrati 3 x 3 in quadratini 2 x 2, e prende di quetsi 4 pixel solo quello con il valore
    #maggiore, per risparmiare memoria RAM, e in questo modo dimezza la dimensione dell'immagine
    tipo_modello.add(layers.MaxPooling2D((2, 2)))

    n_filtri = n_filtri * 2


tipo_modello.add(layers.BatchNormalization())
#usiamo questa funzione che per ogni matrice calcola la media in modo da indicare la rilevanza di un elemento, invece
#che legarlo ad una posizione come farebbe flatten
tipo_modello.add(layers.GlobalMaxPooling2D())


#definiamo il numero di neuroni, 64, e rimettiamo la funzione relu per normalizzare i dati
tipo_modello.add(layers.Dense(64, activation='relu'))

#inseriamo il dropout, ossia l'addestramento con la disattivazione casuale dei neuroni per rinforzare
#l'apprendimento
tipo_modello.add(layers.Dropout(0.3))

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
    image_size=(256, 256),
    batch_size=32,
    shuffle = True
)


dati_validazione = tf.keras.utils.image_dataset_from_directory(
    cartella_dati,
    validation_split=0.2,
    subset="validation",  # Questo dice a TF di prendere il restante 20% per i test
    seed=123,
    image_size=(256, 256),
    #serve per suddividere le foto in comparti, per mandarle alla scheda video senza saturarla immediatamente
    batch_size=32,
    shuffle = True
)

riduci_lr = tf.keras.callbacks.ReduceLROnPlateau(
    monitor="val_loss", 
    factor=0.1,
    patience=5,
    min_lr=1e-6
)

checkpoint = tf.keras.callbacks.ModelCheckpoint(
    filepath="cloud_chamber_model_v4.0.keras",
    monitor="val_loss",
    save_best_only=True
)

early_stop = tf.keras.callbacks.EarlyStopping(
    monitor="val_loss",
    min_delta=0.001,
    patience=5,
    start_from_epoch=6,
    restore_best_weights=True
)
csv_logger = tf.keras.callbacks.CSVLogger(
    filename="storico_addestramento.csv",
    separator=",",
    append=False,
)

storia_addestramento = tipo_modello.fit(
    dati_addestramento,
    validation_data=dati_validazione,
    epochs=15,
    callbacks = [riduci_lr, checkpoint, early_stop, csv_logger]
    
)


print("Modello salvato con successo")

