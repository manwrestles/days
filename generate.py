from PIL import Image, ImageDraw, ImageFont
from datetime import date
import os

# ===== CHANGE THIS DATE IF YOU WANT =====
START_DATE = date(2026, 12, 4)   # Year, Month, Day
# =======================================

today = date.today()
days = (today - START_DATE).days
if days < 0:
    days = 0

# Create image
width, height = 800, 450
img = Image.new("RGB", (width, height), color=(15, 12, 41))
draw = ImageDraw.Draw(img)

# Try to use a nice font, fall back to default
try:
    title_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 36)
    big_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 140)
    small_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 28)
except:
    title_font = ImageFont.load_default()
    big_font = ImageFont.load_default()
    small_font = ImageFont.load_default()

# Draw text
draw.text((width//2, 80), "DAYS SINCE", font=title_font, fill=(180, 180, 220), anchor="mm")
draw.text((width//2, 220), str(days), font=big_font, fill=(167, 139, 250), anchor="mm")
draw.text((width//2, 340), "days have passed", font=small_font, fill=(200, 200, 230), anchor="mm")
draw.text((width//2, 400), f"Started: {START_DATE.strftime('%d %b %Y')}", font=small_font, fill=(140, 140, 180), anchor="mm")

img.save("counter.png")
print(f"Updated: {days} days")
