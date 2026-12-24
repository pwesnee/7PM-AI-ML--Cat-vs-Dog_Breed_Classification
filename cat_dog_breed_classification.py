import streamlit as st
from fastai.vision.all import *

def extract_breed(file_path):  # Abyssinian_115.jog
    this_file_path = Path(file_path)
    parts = this_file_path.stem.split("_")
    breed_name = '-'.join(parts[:-1])
    if file_path[0].isupper():
        breed_name = "CAT = " + breed_name
    else:
        breed_name = "DOG - " + breed_name

    return breed_name

cat_dog_breed_model = load_learner("cat_vs_dog_model_2_7_19_breed.plk.")

def predict(image):
    img = PILImage.create(image)
    resized_img = img.resize((224, 224))
    prediction = cat_dog_breed_model.predict(resized_img)
    breed_index = prediction[1].item()
    confidence = prediction[2][breed_index]
    predicted_class = prediction[0]
    if confidence >= 0.99:
        return f"{predicted_class} - {(confidence *100):.2f}%"
    else:
        return f"Not sure, I amk {(confidence *100):.2f}% sure that it is {predicted_class}"


st.title("Cat and Dog Breed")
st.text("Built by Preslie Tong")

uploaded_file = st.file_uploader("choose an image..", type=["jpg", "png",]
st
