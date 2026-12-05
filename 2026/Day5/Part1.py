filePath = "Buttons.txt"

def convertToOct(decimal):
    number = decimal
    octalDigits = []
    while number >= 8:
        octalDigits.append(str(number % 8))
        number = int(number / 8)
    octalDigits.append(str(number))
    octalDigits.reverse()
    return int("".join(octalDigits))

def applyButton(number, button):
    if button == "bksp":
        if number < 10 and number > -10:
            return 0
        return int(str(number)[:-1])
    if button == "oct":
        return convertToOct(number)
    if button[0] == "*":
        multiplier = int(button[1:])
        return number * multiplier
    if button[0] == "/":
        divisor = int(button[1:])
        return int(number / divisor)
    if "->" in button:
        operands = button.split("->")
        return int(str(number).replace(operands[0], operands[1]))
    if number == 0:
        return int(button)
    return int(str(number) + button)


with open(filePath, "r") as file:
    fileContent = file.read()
    buttons = [button.replace("[","").replace("]","") for button in fileContent.split(" ")]
    startingNumber = 0
    allNumbers = set()
    for button1 in buttons:
        currentNumber1 = applyButton(startingNumber, button1)
        if not currentNumber1 in allNumbers:
            print(str(currentNumber1) +": " + button1)
        allNumbers.add(currentNumber1)
        for button2 in buttons:
            currentNumber2 = applyButton(currentNumber1, button2)
            if not currentNumber2 in allNumbers:
                print(str(currentNumber2) +": " + button1 + " " + button2)
            allNumbers.add(currentNumber2)
            for button3 in buttons:
                finalNumber = applyButton(currentNumber2, button3)
                if not finalNumber in allNumbers:
                    print(str(finalNumber) +": " + button1 + " " + button2 + " "+ button3)
                allNumbers.add(finalNumber)
        

    print("The sum of all the reachable numbers is " + str(sum(allNumbers)))