import os
import tensorflow as tf
import datetime
layers = tf.keras.layers
models = tf.keras.models

n_filters = 32

data_augmentation = tf.keras.Sequential([
    tf.keras.layers.RandomRotation(factor = 0.15, fill_mode = 'constant')

])

model = models.Sequential()

model.add(layers.Input(shape = (256, 256, 3)))
model.add(data_augmentation)

model.add(layers.Rescaling(1. / 255, input_shape = (256, 256, 3)))

for i in range(0, 4):

    if i == 0:
 
        model.add(layers.Conv2D(n_filters, (5, 5), activation='relu'))
    else: 

        model.add(layers.Conv2D(n_filters, (3, 3), activation='relu'))
    

    model.add(layers.MaxPooling2D((2, 2)))

    n_filters = n_filters * 2


model.add(layers.BatchNormalization())

model.add(layers.GlobalMaxPooling2D())



model.add(layers.Dense(64, activation='relu'))


model.add(layers.Dropout(0.3))

       
model.add(layers.Dense(4, activation='softmax'))


model.compile(

    optimizer='adam',
    loss='sparse_categorical_crossentropy',
    metrics=['accuracy']
)


data_folder = "dataset"
train_data = tf.keras.utils.image_dataset_from_directory(
    data_folder,
    validation_split=0.2,    
    subset="training",
    seed=123,
    image_size=(256, 256),
    batch_size=32,
    shuffle = True
)


validation_data = tf.keras.utils.image_dataset_from_directory(
    data_folder,
    validation_split=0.2,
    subset="validation",  
    seed=123,
    image_size=(256, 256),
    batch_size=32,
    shuffle = True
)

reduce_lr = tf.keras.callbacks.ReduceLROnPlateau(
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
    filename="training_history.csv",
    separator=",",
    append=False,
)

train_story = model.fit(
    train_data,
    validation_data=validation_data,
    epochs=15,
    callbacks = [reduce_lr, checkpoint, early_stop, csv_logger]
    
)


print("Model successfully saved")

