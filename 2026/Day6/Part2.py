filePath = "LightConnections.txt"

import math

def findFirstCorner(spiral, connections, visitedNodes):
    for id, neighbours in connections.items():
            neighbourCount = len(neighbours)
            if neighbourCount == 2:
                spiral.append(id)
                visitedNodes.add(id)
                return
    print("Can't find first corner")
    exit()

def isCornerOrBorderNode(id, connections):
    return len(connections[id]) <= 3

def findFirstSquare(connecttions, visitedNodes, gridSideLength):
    firstSquare = []
    findFirstCorner(firstSquare, connections, visitedNodes)
    for nextId in connections[firstSquare[-1]]:
        if len(connections[nextId]) == 3:
            firstSquare.append(nextId)
            break

    distanceCornerToCorner = gridSideLength - 1
    numberOfNodesInFirstSquare = 4 * distanceCornerToCorner
    for _ in range(2, numberOfNodesInFirstSquare):
        lastId = firstSquare[-2]
        currentId = firstSquare[-1]
        for nextId in connections[currentId]:
            if nextId != lastId and isCornerOrBorderNode(nextId, connections):
                firstSquare.append(nextId)
                visitedNodes.add(nextId)
                break
    if numberOfNodesInFirstSquare != len(firstSquare):
        print("Some problem with finding first square")
        exit()
    return firstSquare

def visitableNeighboursCount(connections, id, visitedNodes):
    count = 0
    for neighbour in connections[id]:
        if not neighbour in visitedNodes:
            count = count + 1
    return count

def findInnerSquare(spiral, connections, visitedNodes, previousSideLength, sideLength):
    previousDistanceCornerToCorner = previousSideLength - 1
    previousSquareNodesCount = 4 * (previousDistanceCornerToCorner)
    targetNodesCount = max(4 * (sideLength - 1), 1)
    lengthBefore = len(spiral)
    startOfPreviousSquare = lengthBefore - previousSquareNodesCount

    for i in range(1, previousSquareNodesCount - 1):
        if i % previousDistanceCornerToCorner == 0:
            continue
        outerSquareNode = spiral[startOfPreviousSquare + i]
        for innerSquareNode in connections[outerSquareNode]:
            if innerSquareNode not in visitedNodes:
                spiral.append(innerSquareNode)
                visitedNodes.add(innerSquareNode)
                break
    if len(spiral) != (lengthBefore + targetNodesCount):
        print("Couldn't find inner square")
        exit()

def scaleTuple(scalar, t):
    return tuple([scalar * e for e in t])

def addTuples(lhs, rhs, scalar=1):
    res = []
    for i in range(0, len(lhs)):
        res.append(lhs[i] + scalar * rhs[i])
    return tuple(res)

def tryAssignCoordinates(coordinates, knownCoordinates, sideLengths, increments, startingDirections):
    currentCoord = addTuples((0,0) , increments[0], -1)
    currentIncrementIndex = 0
    currentDirections = [direction for direction in startingDirections]
    currentSquareStart = 0
    foundKnownCoordinates = []
    for length in sideLengths:
        cornerToCorner = length - 1
        nodesInSquare = 4 * cornerToCorner
        for i in range(0, nodesInSquare):
            id = coordinates[currentSquareStart + i][0]
            currentCoord = addTuples(currentCoord,  scaleTuple(currentDirections[currentIncrementIndex] , increments[currentIncrementIndex]))
            coordinates[currentSquareStart + i] = (id, currentCoord)
            if i != 0 and i % cornerToCorner == 0:
                currentDirections[currentIncrementIndex] = -1 * currentDirections[currentIncrementIndex]
                currentIncrementIndex = (currentIncrementIndex + 1) % len(increments)
            if id in knownCoordinates:
                foundKnownCoordinates.append(coordinates[currentSquareStart + i])
        currentSquareStart = currentSquareStart + nodesInSquare
        currentDirections[currentIncrementIndex] = -1 * currentDirections[currentIncrementIndex]
        currentIncrementIndex = (currentIncrementIndex + 1) % len(increments)

    if len(foundKnownCoordinates) != len(knownCoordinates):
        print("Problem when finding coordinates")
        exit()

    mismatch = False
    for i in range(0, len(foundKnownCoordinates)):
        for j in range(1, len(foundKnownCoordinates)):
            diffCoord = addTuples(knownCoordinates[foundKnownCoordinates[i][0]], knownCoordinates[foundKnownCoordinates[j][0]], -1)
            testDiffCoord = addTuples(foundKnownCoordinates[i][1], foundKnownCoordinates[j][1], -1)
            if diffCoord != testDiffCoord:
                mismatch = True
        if mismatch:
            break
    if mismatch == False:
        offset = addTuples(knownCoordinates[foundKnownCoordinates[0][0]], foundKnownCoordinates[0][1], -1)
        for coord in coordinates:
            if coord[0] == 2026:
                print("The coordinates of 2026 are " + str(addTuples(coord[1], offset)))
                exit()



with open(filePath, "r") as file:
    fileContent = file.read()
    connections = dict()
    for line in fileContent.splitlines():
        idAndConnections = line.split("-")
        id = int(idAndConnections[0])
        connectedIds = [int(connectedId) for connectedId in idAndConnections[1].split(",")]
        if id not in connections:
            connections[id] = []
        appendTo = connections[id]
        for connectedId in connectedIds:
            if connectedId not in appendTo:
                appendTo.append(connectedId)
            if connectedId not in connections:
                connections[connectedId] = []
            reverseAppendTo = connections[connectedId]
            if id not in reverseAppendTo:
                reverseAppendTo.append(id)
    idsCount = len(connections)
    gridSideLengthFloat = math.sqrt(idsCount)
    if math.isclose(gridSideLengthFloat * gridSideLengthFloat, float(idsCount)) == False:
        print("Can't easily infer the size of the grid from the number of ids, there must be some gaps")
        exit()

    gridSideLength = int(gridSideLengthFloat)
    sideLengths = [gridSideLength]
    visitedNodes = set()
    spiral = findFirstSquare(connections, visitedNodes, gridSideLength)

    numberOfSquares = int(gridSideLength / 2) + gridSideLength % 2

    for _ in range(1, numberOfSquares):
        previousSideLength = sideLengths[-1]
        nextSideLength = previousSideLength - 2
        sideLengths.append(nextSideLength)
        findInnerSquare(spiral, connections, visitedNodes, previousSideLength, nextSideLength)

    knownCoordinates = { 1: (47,30), 2: (29,59), 3:(56,35)}
    coordinates = [(id, (-1, -1)) for id in spiral]

    increments =  [(1,0), (0,1)]
    tryAssignCoordinates(coordinates, knownCoordinates, sideLengths,increments, [1,1])
    tryAssignCoordinates(coordinates, knownCoordinates, sideLengths,increments, [-1,1])
    tryAssignCoordinates(coordinates, knownCoordinates, sideLengths,increments, [1,-1])
    tryAssignCoordinates(coordinates, knownCoordinates, sideLengths,increments, [-1,-1])

    increments =  [(0,1), (1,0)]
    tryAssignCoordinates(coordinates, knownCoordinates, sideLengths,increments, [1,1])
    tryAssignCoordinates(coordinates, knownCoordinates, sideLengths,increments, [-1,1])
    tryAssignCoordinates(coordinates, knownCoordinates, sideLengths,increments, [1,-1])
    tryAssignCoordinates(coordinates, knownCoordinates, sideLengths,increments, [-1,-1])