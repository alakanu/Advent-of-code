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

def tryButtons(buttons, current):
    outcomes = []
    for button in buttons:
        outcomes.append(applyButton(current, button))
    return outcomes

with open(filePath, "r") as file:
    fileContent = file.read()
    buttons = [button.replace("[","").replace("]","") for button in fileContent.split(" ")]
    frontier = set()
    frontier.add(0)
    exploredNumbers = set()
    while True:
        if all(n in exploredNumbers for n in frontier):
            break
        newFrontier = set()
        for n in frontier:
            if n in exploredNumbers:
                continue
            exploredNumbers.add(n)
            results = tryButtons(buttons, n)
            for newNumber in results:
                if newNumber > 9999 or newNumber in exploredNumbers:
                    continue
                newFrontier.add(newNumber)
        frontier = newFrontier

    print("The sum of all the reachable numbers is " + str(sum(exploredNumbers)))