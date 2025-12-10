import random
Shonen = ["jujutsu kaisen","naruto","boruto","demon slayer", "yosuga no sora"]
Seinen = ["Berserk","Vagabond","Vinland Saga","Jojo Part 7"]
Romance = ["Love is war","Domestic kanojo","Rent a girlfriend","Oregairu"]

print("Welcome To RNG Anime recommendation")

choices = input("Which genre do you want? (Shonen / Seinen/ Romance: ").lower()

if choices == "shonen":
    print("You should watch", random.choice(Shonen))
elif choices == "seinen":
    print("You should watch", random.choice(Seinen))
elif choices == "romance":
    print("You should watch", random.choice(Romance))

else:
    print("We dont have that kind of genre")
