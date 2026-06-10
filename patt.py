
open("patt.txt", "w").write("")
for i  in range(1 ,5):
    for j in range(i):
        print("*",end="")
        open("patt.txt","a").write("*")
    print()
    open("patt.txt","a").write("\n")
