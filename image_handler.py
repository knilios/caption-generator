"""handle saving the image and returning the path to the image"""
import os
def save_image(image):
    """save the image to the static folder and return the path to the image"""
    image_path = os.path.join('static', image.filename)
    image.save(image_path)
    return image_path
