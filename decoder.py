from stegano import lsb

text = lsb.reveal("secret.png")

print("Скрытое сообщение:", text)