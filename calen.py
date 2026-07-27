def is_leap(year):
    leap = False
    not_leap = True
    
    # Write your logic here
    resu = year & 4
    resu2 = year % 400
    resu3 = year % 100
    if resu2 == 0 and resu == 0:
        return not_leap
    elif resu == 0 and not resu3 == 0:
        return not_leap
    elif resu == 0 and resu2 == 0:
        return not_leap
    elif resu3 == 0 or resu2 != 0:
        return leap
        

        

year = int(input())
print(is_leap(year))