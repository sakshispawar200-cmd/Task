open("code.txt", "a").write("\n")
for i in range(1, 5):
    txt = ""
    for j in range(i):
        txt += str(i)
        print(i,end="")
        open("code.txt", "a").write(str(i)+" ")
    print()
    open("code.txt", "a").write("\n") 