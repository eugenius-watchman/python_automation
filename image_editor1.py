from PIL import Image, ImageEnhance, ImageFilter
import os

path = './images'
pathOut = '/editedImages'


for filename in os.listdir(path):
    img = Image.open(f"{path}/{filename}")
    
    edit = img.filter(ImageFilter.SHARPEN).convert('L').rotate(-90)
    
    factor = 1.5
    image_enhancer = ImageEnhance.Contrast(edit)
    edit = image_enhancer.enhance(factor)
    
    clean_name = os.path.splitext(filename)[0]
    
    edit.save(f".{pathOut}/{clean_name}_edited.jpg")
    