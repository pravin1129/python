def addition(input1, input2):

    print("addition result:", int(input1) + int(input2))


def substraction(input1, input2):

    print("substraction result:", int(input1) - int(input2))

def multyplication(input1, input2):

    print("multyplication result:", int(input1) * int(input2))


def division(input1, input2):

    print("division result:", int(input1) / int(input2))


if __name__ == '__main__':
    input1 = input("Enter first number: ")
    input2 = input("Enter second number: ")
    print("input1: input2:", input1, input2)

    addition(input1, input2)
    substraction(input1, input2)
    multyplication(input1, input2)
    division(input1, input2)