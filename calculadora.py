print("=================CALCULADORA=================")
while 0 ==0:
    num = float(input("\nDigite o primeiro numero: "))
    print("Selecione a operação 1-soma 2-sub 3-mult 4-div")
    op = int(input("\nOpeção:  "))
    num2 = float(input("\nDigite o segundo numero: "))
    if op == 1:
        resu = num + num2
        print("Resultado:",resu)
    elif op == 2:
        resu = num - num2
        print("Resultado:",resu)
    elif op == 3:
        resu = num * num2
        print("Resultado:",resu)
    elif op == 4:
        resu= num / num2
        print("Resultado:",resu)
