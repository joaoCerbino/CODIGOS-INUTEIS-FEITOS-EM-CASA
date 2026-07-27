def hanoi(n,torre1,torre2,torre3):
    if n == 1:
        print(f"O disco {n} saiu da {torre1} moveu para a {torre3}")
        return
    hanoi(n -1,torre1,torre3,torre2)
    print(f"O disco {n} saiu da {torre1} moveu para a {torre3}")
    hanoi(n -1,torre2,torre1,torre3)
    
    
hanoi(4,"A","B","C")