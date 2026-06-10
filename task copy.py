open("task.txt", "w").write("")
for i in range(1,5):
    for j in range(i):
        print(i,end=" ")
        open("task.txt", "a").write(str(i)+" ")
    print()
    open("task.txt", "a").write("\n")
