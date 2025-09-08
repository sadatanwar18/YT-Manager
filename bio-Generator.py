name = input("Enter you name:!! ").strip()
profession = input("Enter your Profession: ").strip()
passion = input("Enter your Passion: ").strip()
emoji = input("Enter your Fav Emoji: ").strip()
website = input("Enter your PortFolio: ").strip()

print("\n Choose your styles: ")
print("1. Simple Lines ")
print("2. Vertical Lines ")
print("3. Emoji Sandwich ")

style = input("Enter 1, 2 or 3").strip()

def generate_bio(style):
    if style == '1':
        return f"{emoji}  {name}  |  {profession} \n💡  {passion} \n {website}"
    elif style == '2':
        return f"{emoji} {name}\n {profession}🔥\n {passion}\n {website}🔥"
    elif style == '3':
        return f"{emoji*3}\n {name} - {profession}\n {passion}\n {website} \n {emoji*3}"


bio = generate_bio(style)

print("\n Your stylish bio: \n")
print("*" * 50)
print(bio)
print("*" * 50)
