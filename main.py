from random import randint

secret_number = randint(1, 10)

num = int(input("Men bir son o'ylayman, 1 dan 10 gacha, siz uni toping: "))

if num == secret_number:
    print("Tabriklayman, siz to'g'ri topdingiz!")
else:
    print(f"Afsuski, siz noto'g'ri topdingiz. Men o'ylagan son {secret_number} edi.")
