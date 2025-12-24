def on_square(n):
    iteration=0
    for i in range(0,n):
        for j in range(0,n):
            print("*", end=" ")
            iteration+=1
        print("")
    print("\nWhen n is", n, "Iteration becomes", iteration)

on_square(2)
on_square(4)
on_square(10)
print("\nWith every 'n' the time taken equals n^2")
print("O(n^2)")
