print("Calculadora simples das 4 operções matemáticas:")

try: 
    digitado = input ("digite sum, área soma, sub para subtração, mul para multiplicação ou div para divisão: ")
    # o  in é uma forma resumida desse if: if digitado == "sum": or digitado == "sub" or digitado == "multi" or digitado == == "div:")
    if digitado in ["sum", "sub", "multi" ,"div"]:
        if(digitado == "sum"): 
            numero1 = float(imput("digite o numero 1:"))
            numero2 = float(imput("digite o numero 2:"))

            soma == numero1 + numero2
            print(soma)

        elif(digitado == "sub"):
            numero1 = float(imput("digite o numero 1:"))
            numero2 = float(imput("digite o numero 2:"))

            subtração == numero1 - numero2 
            print(subtração)

        elif(digitado == "multi"):
            numero1 = float(imput("digitado o numero 1:"))    
            numero2 = float(imput("digitado o numero 2:"))

            multiplicação == numero1 * numero2
            print(multiplicação)

        elif(digitado == "div"):  
            numero1 = float(imput("digite o numero 1:"))    
            numero2 = float(imput("digite o numero 2:"))

        divisão = numero1 / numero2
        print(divisão)
except ValueError:
    print("entrada inválida! Certifique-se de digitar apenas números válidos para os cálculos.")