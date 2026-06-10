n = int(input("enter rows: "))
open("pamul.txt","w").write("")

for i in range(n):
    txt= "####"
    print(txt)
    open("pamul.txt","a").write(txt + "\n")