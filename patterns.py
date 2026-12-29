def patterns(n):
    for i in range(n):
        for j in range(n):
            if j<=i:
                print("*",end="")
            else:
                print(" ",end="")
        print()

patterns(5)


def patterns(n):
    for i in range(n):
        for j in range(n):
            if j>=i:
                print("*",end="")
            else:
                print(" ",end="")
        print()

patterns(5)