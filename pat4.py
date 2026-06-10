open("pat.txt", "w").write("")
num=1
for i in range(1,5):
    for j in range(i):
        print(num,end=" ")
        open("pat.txt", "a").write(str(i)+" ")
        num += 1
    print()
    open("pat.txt", "a").write("\n")
