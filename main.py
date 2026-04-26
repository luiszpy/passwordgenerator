import secrets
import string
select = int(input("[1]new password""\n""[2]keep password""\n"))
newpass = False
if select == 1:
    newpass = True
while newpass == True:
    def gerar_senha_segura(tamanho=int(input("size:""\n"))):
        caracteres = string.ascii_letters + string.digits + string.punctuation
        senha = ''.join(secrets.choice(caracteres) for _ in range(tamanho))
        return senha
    password = gerar_senha_segura()
    print(password)
    again = int(input("again?""\n""[1]yes""\n""[2]no""\n"))
    if again == 1:
        newpass = True
    elif again == 2:
        newpass = False
        kpass = int(input("keep passowrd?""\n""[1]yes""\n""[2]no""\n"))
        if kpass == 1:
            site = str(input("site or app:""\n"))
            nickname = str(input("nickname:""\n"))
            with open(".login.txt", "a", encoding="utf-8") as login:
                login.write(site+" - "+nickname+" - "+password+"\n")
                print("sucess")

    else:
        print("inavlid")
        again = int(input("again?""\n""[1]yes""\n""[2]no""\n"))

if select == 2:
    site = str(input("site or app:""\n"))
    nickname = str(input("nickname:""\n"))
    password = str(input("pasword:""\n"))
    with open(".login.txt", "a", encoding="utf-8") as login:
        login.write(site+" - "+nickname+" - "+password+"\n")
        print("success")