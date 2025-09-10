while True:
    try :

        num1 = float(input("Enter first Number : "))
        num2 = float(input("Enter the second Number : "))
        
        print("Please choose the operation from the below options : ")
        print("\"+\" for Addition")
        print("\"-\" for Subtraction")
        print("\"*\" for Multiplication")
        print("\"/\" for Division")
        print("\"//\" for floor division")
        print("\"%\" for modulus")
        print("** for Exponentiation")

        operation = input("Enter the operation : ")
      
        match operation:

            case "+" :

                print(f"{num1} + {num2} = {num1 + num2}")

            case "-" :

                print(f"{num1} - {num2} = {num1 - num2}")

            case "*" :

                print(f"{num1} * {num2} = {num1 * num2}")

            case "/" :

                try: 

                    print(f"{num1} / {num2} = {num1 / num2}")

                except Exception as divException:

                    print("Error : Division with \"0\" is not accepted........")
                
            case "//" :

                print(f"{num1} // {num2} = {num1//num2}")

            case "%" :

                print(f"{num1} % {num2} = {num1%num2}")
                
            case "**" :

                print(f"{num1} ** {num2} = {num1**num2}")

            case _:

                print("Invalid operation selected.")

        Exit = input("Enter \"Q\" to exit or Press any key to continue....")
        
        if Exit.upper() == "Q" :
            
            break
                
    except Exception as e:

        print("Please Enter a valid input.......")
            