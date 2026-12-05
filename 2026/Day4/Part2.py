filePath = "BarCodes.txt"

def allWildcards(code):
    for c in code:
        if c != "?":
            return False
    return True

def charactersMatch(lhs, rhs):
    return lhs == "?" or rhs == "?" or lhs == rhs

def checkCharactersMatch(code, begin, end, patternLength, patternsCount):
    for i in range(begin, end):
        lastRealCharacterMatched = code[i]
        for j in range(0, patternsCount):
            characterToMatch = code[j * patternLength + i]
            if charactersMatch(lastRealCharacterMatched, characterToMatch) == False:
                return False
            if lastRealCharacterMatched == "?" and characterToMatch != "?":
                lastRealCharacterMatched = characterToMatch
    return True

def checkPatternOfLength(code, patternLength):
    codeLength = len(code)
    extraCharactersCount = codeLength % patternLength
    patternsCount = int(codeLength / patternLength)
    return checkCharactersMatch(code, 0, extraCharactersCount, patternLength, patternsCount + 1) and checkCharactersMatch(code, extraCharactersCount, patternLength, patternLength, patternsCount)

with open(filePath, "r") as file:
    fileContent = file.read()
    code = fileContent.replace("\n","")
    instructionsCount = 0    
    if allWildcards(code):
        instructionsCount = instructionsCount + 1
        print("The minimum number of instructions is " + str(instructionsCount))
        exit()

    minLength = 1
    codeLength = len(code)
    while minLength < codeLength:
        if checkPatternOfLength(code, minLength):
            instructionsCount = instructionsCount + minLength
            break
        minLength = minLength + 1

    if minLength == codeLength:
        instructionsCount = instructionsCount + minLength

    print("The minimum number of instructions is " + str(instructionsCount))