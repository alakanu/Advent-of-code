filePath = "Forest.txt"

with open(filePath, "r") as file:
    forestFileContent = file.read()
    forestLines = forestFileContent.splitlines()
    forest = [[1 if spot == "#" else 0 for spot in line ] for line in forestLines]
    forestRowsCount=len(forest)
    forestColumnsCount = len(forest[0])
    squaresCount = 0
    for i in range(0, forestRowsCount - 1):
        for j in range(0, forestColumnsCount - 1):
            if forest[i][j] == 0:
                continue
            sideLengthUpperbound = min(forestRowsCount - i, forestColumnsCount - j)
            for k in range(1, sideLengthUpperbound):
                otherVerticesCount = forest[i + k][j] + forest[i + k][j + k] + forest[i][j + k]
                if otherVerticesCount != 3:
                    continue
                squaresCount = squaresCount + 1

    print("The number of squares is  " + str(squaresCount))