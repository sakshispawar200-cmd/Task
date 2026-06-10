n = int(input("enter rows:"))

open("patt3.txt","w").write("")
for i in range(n,0,-1):
    print("*" * i)
    text = "*" * i

    open("patt3.txt","a").write(text)
    open("patt3.txt","a").write("\n")