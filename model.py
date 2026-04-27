import os
from transformers import pipeline
from huggingface_hub import login

login(os.getenv("HF_TOKEN"))


nsfw_classifier = pipeline(
    "image-classification",
    model="Falconsai/nsfw_image_detection"
)

def predict_nsfw(image):
    result = nsfw_classifier(image)

    nsfw_score = 0

    for r in result:
        if r['label'].lower() == 'nsfw':
            nsfw_score = r['score']

    confidence = nsfw_score * 100

    return confidence