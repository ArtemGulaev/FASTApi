from fastapi import APIRouter, UploadFile, File, Form
from fastapi.responses import StreamingResponse
from PIL import Image, ImageDraw, ImageFont
import io

router = APIRouter(prefix="/image", tags=["Image"])


@router.post("/edit")
async def edit_image(
    file: UploadFile = File(...),
    shift: int = Form(...),
    text: str = Form(...)
):
    # Читаем изображение
    image_bytes = await file.read()
    image = Image.open(io.BytesIO(image_bytes)).convert("RGB")

    # --- 1. Сдвиг палитры ---
    pixels = image.load()
    width, height = image.size

    for x in range(width):
        for y in range(height):
            r, g, b = pixels[x, y]

            # сдвиг с ограничением 0–255
            r = max(0, min(255, r + shift))
            g = max(0, min(255, g + shift))
            b = max(0, min(255, b + shift))

            pixels[x, y] = (r, g, b)

    # --- 2. Добавление текста ---
    draw = ImageDraw.Draw(image)

    try:
        font = ImageFont.truetype("arial.ttf", 30)
    except:
        font = ImageFont.load_default()

    draw.text((10, 10), text, fill=(255, 255, 255), font=font)

    # --- 3. Возврат изображения ---
    img_io = io.BytesIO()
    image.save(img_io, format="JPEG")
    img_io.seek(0)

    return StreamingResponse(img_io, media_type="image/jpeg")