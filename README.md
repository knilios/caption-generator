# Image Caption Generator

A small Flask web app that lets you upload an image and generates an AI caption using the BLIP image captioning model.

## Run Locally

1. Create and activate a virtual environment:

```powershell
python -m venv venv
venv\Scripts\activate
```

2. Install dependencies:

```powershell
pip install -r requirements.txt
```

3. Start the app:

```powershell
python server.py
```

4. Open in your browser:

`http://127.0.0.1:5000`

## Run Tests

```powershell
python -m pytest -q
```
