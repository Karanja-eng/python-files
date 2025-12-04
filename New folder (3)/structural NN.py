import tensorflow as tf
from keras.applications import ResNet152V2
from keras.layers import Dense,GlobalAveragePooling2D, Conv2D, Input, concatenate
from keras.models import Model
import numpy as np
from sklearn.model_selection import train_test_split
import albumentations as A
from pathlib import Path
import cv2

class StructuralPlanAnalyzer:
    def __init__(self, base_model='resnet152'):
        self.image_size = (512, 512)
        self.nase_model = self._create_base_model(base_model)
        self.model = self._build_full_model()
        self.augmentation = self._create_augmentation_pipeline()
    def _create_base_model(self, model_name):
        if model_name == 'resnet152':
            base = ResNet152V2(
                weights = 'imagnet', include_top = False, input_shape=(*self.image_size, 3)
            )
            #Freeze early layers
            for layers in base.layers[:100]:
                layers.trainable = False
            return base
    def _build_full_model(self):
        #feature extraction branch
        plan_input = Input(shape=(*self.image_size, 3))
        x = self.base_model(plan_input)
        x = GlobalAveragePooling2D()(x)
        shared_features = Dense(1024, activation='relu')(x)
        #Multiple task-specific heads

        #Beam detection branch
        beam_features = Dense(512, activation='relu')(shared_features)
        beam_output = Dense(256, activation='relu', name = 'beam_features')(beam_features)
        beam_type = Dense(4, activation= 'softmax', name = 'beam_type')(beam_output)#interior/exterior/transfer
        beam_dims = Dense(4, name='beam_dimensions')(beam_output) #x,y width, depth
        beam_loads = Dense(3, name='beam_loads')(beam_output)#dead,live,imposed

        #column detection branch
        column_features = Dense(512, activation='relu')(shared_features)
        column_output = Dense(256, activation='relu', name='column_features')(column_features)
        column_pos = Dense(3, name='column_position')(column_output)#x, y rotation
        column_dims = Dense(3, name='column_position')(column_output) # width, depth . height

        #Dimension analysis branch
        dim_features = Dense(512, activation='relu')(shared_features)
        dim_output = Dense(256, activation = 'relu',name='dimension_features')(dim_features)
        global_dims = Dense(10, name='global_dimensions')(dim_output)

        #overal dimesnions
        model = Model(inputs = plan_input, outputs = [beam_type, beam_dims, beam_loads, column_pos, column_dims, global_dims])
        model.compile(optimizer='adam', 
                    loss={'beam_type': 'categorical_crossentropy',
                            'beam_dimensions': 'mse',
                            'beam_loads': 'mse',
                            'column_position': 'mse',
                            'global_dimensions': 'mse'},
                    loss_weights={
                        'beam_type': 1.0,
                        'beam_dimesnsions': 1.0,
                        'beam_loads': 0.8,
                        'column_position': 1.0,
                        'column_dimensions': 1.0,
                        'global_dimesnsions': 0.5
                    })
        return model
    def _create_augmentation_pipeline(self):
        return A.Compose([
            A.RandomRotate90(p=0.5),
            A.OneOf([A.IAAAdditiveGaussiannoise(),
                                             A.GaussNoise(),], p = 0.2),
            A.OneOf([A.MotionBlur(p = 0.2),
                     A.MedianBlur(blur_limit=3, p =0.1),
                     A.Blur(blur_limit=3, p= 0.1),],
                     p=0.2),
            A.OneOf([A.OpticalDistortion(p=0.3),
                     A.GridDistortion(p=0.1),
                     A.IAAPiecewiseAffine(p = 0.3),],
                     p=0.2),
            A.ShiftScaleRotate(shift_limit=0.0625, scale_limit = 0.2, rotate_limit=45, p=0.2),
        ])
    def train(self,train_data, validation_data, epochs= 5):
        return self.model.fit(
            train_data, 
            validation_data=validation_data, 
            epochs=epochs,
            callbacks=[tf.keras.callbacks.EarlyStopping(patience= 5),
                       tf.keras.callbacks.ReducedLROnPlateau(),
                       tf.keras.callbacks.ModelCheckpoint(
                           'best_model.h5', save_best_only=True
                       )]
        )

class Drawinggenerator:
    def __init__(self):
        self.encoder = self._build_encoder()
        self.decoder = self._build_decoder()
        self.descriminator = self._build_discriminator()
        self.gan = self._build_gan()
    def _build_encoder(self):
        #Encoder for structural data
        input_data = Input(shape=(None, None, 1))
        x = Conv2D(64, 3, activation='relu',padding='same')(input_data)
        x = Conv2D(128, 3, activation='relu', padding='same')(x)
        encoded= Conv2D(256, 3, activation = 'relu', padding='same')(x)
        return Model(input_data, encoded)
    def _build_decooder(self):
        #Decoder for generating Drawings
        encoded_input = Input(shape=(None, None, 256))
        x = Conv2D(64, 3, strides=2, padding='same')(encoded_input)
        x = Conv2D(64, 3, activation ='relu', padding='same')(x)
        decoded = Conv2D(1, 3, activation = 'sigmoid', padding='same')(x)
        return Model(encoded_input, decoded)
    def _build_discriminator(self):
        #discriinator for GAN training
        input_img = Input(shape=(None, None, 1))
        x = Conv2D(64, 3, strides=2, padding='same')(input_img)
        x = Conv2D(128, 3, strides =2, padding='same')(x)
        x = Conv2D(256, 3, strides =2, padding='same')(x)
        validity = Conv2D(256, 3, strides=2, padding='same')(x)
        return Model(input_img, validity)
    def _build_gan(self):
        #Commbined Gan Model
        self.descriminator.trainable=False
        gan_input = Input(shape=(None, None, 1))
        








