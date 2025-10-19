from guizero import App,Text,Picture
from PIL import Image

img = Image.open('hopqua.png')
img.thumbnail((400, 400)) # Ảnh sẽ được thu nhỏ để vừa trong khung 400x400
img.save('hopqua.png')
app = App(title = "Thiệp chúc mừng" , height= 1000, width= 1000)
text = Text(app,text = "Chúc mừng sinh nhật!")
picture = Picture(app, image= "hopqua.png")
text2 =Text(app,text = "Khám phá những điều kì diệu bên trong!")
app.display()