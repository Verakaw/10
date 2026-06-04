from PIL import Image
from PIL import ImageFont, ImageDraw
dict = {"8 марта": '8croped.jpg', "Новый год": 'noviygod.jpg', "День рождение": 'dr.jpg', "День учителя": 'teacherday.jpg'}
a = input('Ваш праздник: ')
if a in dict:
    img = Image.open(dict[a])
    img.show()
else:
    print("вы опечатались")