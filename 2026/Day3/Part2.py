import timeit

filePath = "Forest.txt"

def debugPrint(forest, i, j, s, t):
    forestDebug = [[". " for _ in line] for line in forest]
    
    forestDebug[i][j] = "# "
    u = i + s
    v = j + t
    forestDebug[u][v] = "# "
    u = u + t
    v = v - s
    forestDebug[u][v] = "# "
    u = u - s
    v = v - t
    forestDebug[u][v] = "# "

    for line in forestDebug:
        for char in line:
            print(char, end="")
        print()
    print()
 
def solver():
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
                # Check aligned squares
                alignedSquareSideLengthUpperbound = min(forestRowsCount - i, forestColumnsCount - j)
                for k in range(1, alignedSquareSideLengthUpperbound):
                    otherVerticesCount = forest[i + k][j] + forest[i + k][j + k] + forest[i][j + k]
                    if otherVerticesCount != 3:
                        continue
                    squaresCount = squaresCount + 1
                    #print("Square number " + str(squaresCount) + " found!")
                    #debugPrint(forest, i, j, 0, k)
                # Check rotated squares
                rotatedSquaredMaxRowIndex = min(j + 1, forestRowsCount - i)
                rotatedSquareMaxColumnIndex = min(forestColumnsCount - j, forestRowsCount - i)
                
                for s in range(1, rotatedSquaredMaxRowIndex):
                    for t in range(1, rotatedSquareMaxColumnIndex):
                        if i + s + t >= forestRowsCount:
                            break 
                        u = i + s
                        v = j + t
                        otherVerticesCount = forest[u][v]
                        u = u + t
                        v = v - s
                        otherVerticesCount = otherVerticesCount + forest[u][v]
                        u = u - s
                        v = v - t
                        otherVerticesCount = otherVerticesCount + forest[u][v]

                        if otherVerticesCount != 3:
                            continue
                        squaresCount = squaresCount + 1
                        #print("Square number " + str(squaresCount) + " found!")
                        #debugPrint(forest, i, j, s, t)
                

        #print("The number of squares is  " + str(squaresCount))

print(timeit.timeit(solver, number=1))