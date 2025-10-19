from guizero import App,Text,Picture
from PIL import Image

img = Image.open('hopqua.png')
new_width = 200
width, height = img.size
aspect_ratio = height / width
new_height = int(new_width * aspect_ratio)
resized_img = img.resize((new_width, new_height))
resized_img.save('anh_resized.jpg')
app = App(title = "Thiệp chúc mừng" , height= 1000, width= 1000)
text = Text(app,text = "Chúc mừng sinh nhật!")
picture = Picture(app, image= "hopqua.png",width=200,height=200)
text2 =Text(app,text = "Khám phá những điều kì diệu bên trong!")
app.display()