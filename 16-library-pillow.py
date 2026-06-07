from PIL import Image, ImageDraw

img = Image.new("RGB", (500, 500), color = "blue")

draw = ImageDraw.Draw(img)
draw.text((110, 110), "Hello World!", fill="red")
draw.rectangle((50, 50, 50, 100), outline="red", fill="green", width=5)
draw.ellipse(
    (10, 10, 50, 50), outline="red", fill="green", width=5)

img.save("test.png")

