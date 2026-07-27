def minion_game(string):
    pontução_s = 0
    pontução_k = 0
    
    
    for i in string:
        if i == "A" or i == "E" or i == "I" or i == "O" or i == "U":
            pontução_k = pontução_k + 1
        else:
            pontução_s = pontução_s + 1
    if pontução_k == pontução_s:
        print("Drawse")
    elif pontução_s > pontução_k:
        print("kevin",pontução_k)
    else:
        print("Stuart",pontução_s)

        

    # your code goes here
    
if __name__ == '__main__':
    s = input()
    minion_game(s)