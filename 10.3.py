from PIL import Image
from PIL import ImageFont, ImageDraw
dict = {"8 марта": '8marta.jpg', "Новый год": 'noviygod.jpg', "День рождение": 'dr.jpg', "День учителя": 'teacherday.jpg'}
font = ImageFont.truetype("arialbd.ttf", 40)
a = input('Ваш праздник: ')
img = Image.open(dict[a])
imgdrow = ImageDraw.Draw(img)
name = input('Имя: ')
if a in dict:
    imgdrow.text((10, 10), (f"{name} , поздравляю!"), font=font)
    img.save('podpiska.png')
    img2 = Image.open('podpiska.png')
    img2.show()
else:
    print("вы опечатались")
