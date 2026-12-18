from stegano import lsb

text = input("Введите секретное сообщение: ")

image = lsb.hide("image.png", text)
image.save("secret.png")

