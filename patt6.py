open("patt6.txt","w").write("")

for i in range(1,5):

    txt= "*" * i 
    print(txt)
    open("patt6.txt","a").write(txt + "\n")