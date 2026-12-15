import tensorflow as tf
import numpy as np
import matplotlib.pyplot as plt
from tensorflow.keras.applications import VGG19
from tensorflow.keras.preprocessing import image
from tensorflow.keras.applications.vgg19 import preprocess_input
import os

# Load and preprocess images
def load_image(img_path, max_dim=512):
    if not os.path.isfile(img_path):
        raise FileNotFoundError(f"Image file not found: {img_path}")
    
    img = image.load_img(img_path, target_size=(max_dim, max_dim))
    img = image.img_to_array(img)
    img = np.expand_dims(img, axis=0)
    img = preprocess_input(img)
    return img

def deprocess_image(img):
    img = img.copy()
    img = img.reshape((img.shape[1], img.shape[2], 3))
    img = img + [103.939, 116.779, 123.68]
    img = img[:, :, ::-1]
    img = np.clip(img, 0, 255).astype('uint8')
    return img

# Load pre-trained VGG19 model + higher level layers
def get_model():
    model = VGG19(include_top=False, weights='imagenet')
    model.trainable = False
    return model

def get_content_and_style_models(model):
    content_layers = ['block5_conv2']
    style_layers = ['block1_conv1', 'block2_conv1', 'block3_conv1', 'block4_conv1', 'block5_conv1']
    
    content_model = tf.keras.models.Model([model.input], [model.get_layer(name).output for name in content_layers])
    style_model = tf.keras.models.Model([model.input], [model.get_layer(name).output for name in style_layers])
    
    return content_model, style_model

def get_features(model, img):
    features = model(img)
    return [tf.keras.applications.vgg19.preprocess_input(f[0]) for f in features]

# Define loss functions
def content_loss(content, target):
    return tf.reduce_mean(tf.square(content - target))

def style_loss(style, target):
    s = tf.reduce_mean(tf.square(tf.linalg.einsum('bijc,bijd->bcd', style, target) - tf.linalg.einsum('bijc,bijd->bcd', style, style)))
    return s

# Combine content and style losses
def total_loss(content_weight, style_weight, content_features, style_features, generated_image_features):
    c_loss = content_loss(content_features[0], generated_image_features[0])
    s_loss = 0
    for style, gen_style in zip(style_features, generated_image_features[1:]):
        s_loss += style_loss(style, gen_style)
    s_loss *= style_weight / len(style_features)
    return content_weight * c_loss + s_loss

# Optimization step
def compute_grads_tape(generated_img, model, content_features, style_features):
    with tf.GradientTape() as tape:
        generated_img_features = get_features(model, generated_img)
        loss = total_loss(content_weight, style_weight, content_features, style_features, generated_img_features)
    grads = tape.gradient(loss, generated_img)
    return loss, grads

def train_step(generated_img, model, content_features, style_features, optimizer):
    loss, grads = compute_grads_tape(generated_img, model, content_features, style_features)
    optimizer.apply_gradients([(grads, generated_img)])
    return loss

# Main function
def neural_style_transfer(content_img_path, style_img_path, output_img_path):
    try:
        content_img = load_image(content_img_path)
        style_img = load_image(style_img_path)
    except FileNotFoundError as e:
        print(e)
        return
    
    generated_img = tf.Variable(content_img, dtype=tf.float32)

    model = get_model()
    content_model, style_model = get_content_and_style_models(model)
    
    content_features = get_features(content_model, content_img)
    style_features = get_features(style_model, style_img)

    optimizer = tf.keras.optimizers.Adam(learning_rate=0.02)
    
    content_weight = 1e4
    style_weight = 1e-2

    for i in range(1000):
        loss = train_step(generated_img, model, content_features, style_features, optimizer)
        if i % 100 == 0:
            print(f"Iteration {i}, Loss: {loss.numpy()}")
    
    output_img = deprocess_image(generated_img.numpy())
    plt.imsave(output_img_path, output_img)
    plt.imshow(output_img)
    plt.show()

# Example usage with updated image path
neural_style_transfer(
    'C:/Users/leekh/Downloads/CODING/projects_storage/Neural_Style/roman wwe.jpg', 
)
