processor = None
model = None
device = None


def _load_model_once():
    global processor, model, device
    if processor is None or model is None:
        import torch
        from transformers import BlipProcessor, BlipForConditionalGeneration

        device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
        processor = BlipProcessor.from_pretrained("Salesforce/blip-image-captioning-base")
        model = BlipForConditionalGeneration.from_pretrained("Salesforce/blip-image-captioning-base")
        model.to(device)
        model.eval()

def generate_caption(image_path):
    from PIL import Image
    import torch

    _load_model_once()
    raw_image = Image.open(image_path).convert('RGB')
    inputs = processor(raw_image, return_tensors="pt").to(device)
    with torch.no_grad():
        out = model.generate(**inputs)
    caption = processor.decode(out[0], skip_special_tokens=True)
    return caption

