import os
from flask import Flask, request, render_template
from image_handler import save_image
from caption_handler import generate_caption

app = Flask(__name__)

os.makedirs('static', exist_ok=True)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/submit', methods=['POST'])
def submit():
    if 'image' not in request.files or request.files['image'].filename == '':
        return render_template('index.html', error='No image file was uploaded.')

    image = request.files['image']
    image_path = save_image(image)
    caption = generate_caption(image_path)
    image_url = '/' + image_path.replace(os.sep, '/')
    return render_template('index.html', caption=caption, image_url=image_url)

if __name__ == '__main__':
    app.run(debug=True)