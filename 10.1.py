from PIL import Image
from PIL import ImageFont, ImageDraw
img = Image.open('8marta.jpg')
res = img.crop((0, 0, 850, 850))
res.save('8croped.jpg')