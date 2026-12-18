filePath = "LightConnections.txt"

import math

def findFirstCorner(connections, concentricSquares, visitedNodes):
    for id, neighbours in connections.items():
            neighbourCount = len(neighbours)
            if neighbourCount == 2:
                concentricSquares[0].append((id, (-1,-1)))
                visitedNodes.add(id)
                return True
    return False

def findFirstBorder(connections, concentricSquares, visitedNodes, sideLength):

    if findFirstCorner(connections, concentricSquares, visitedNodes) == False:
        print("Can't find initial corner")
        return False
    
    distanceBetweenCorners = sideLength - 1
    targetNodeCount = 4 * distanceBetweenCorners
    while True:
        currentId = concentricSquares[0][-1][0]
        while len(concentricSquares[0]) % distanceBetweenCorners != 0:
            for neighbour in connections[currentId]:
                if neighbour in visitedNodes:
                    continue
                if len(connections[neighbour]) == 3:
                    concentricSquares[0].append((neighbour, (-1,-1)))
                    visitedNodes.add(neighbour)
                    currentId = neighbour
                    break
        if len(concentricSquares[0]) == targetNodeCount:
            return True   
        cornerFound = False
        for neighbour in connections[currentId]:
            if neighbour in visitedNodes:
                continue
            neighbourCount = connections[neighbour]
            if len(connections[neighbour]) == 2:
                concentricSquares[0].append((neighbour, (-1,-1)))
                visitedNodes.add(neighbour)
                currentId = neighbour
                cornerFound = True
                break
        if cornerFound == False:
            print("Cannot find a corner")
            return False

def visitableNeighboursCount(connections, id, visitedNodes):
    count = 0
    for neighbour in connections[id]:
        if not neighbour in visitedNodes:
            count = count + 1
    return count

def findNextCorner(connections, concentricSquares, visitedNodes):
    aRandomNodeNextToLastCorner = concentricSquares[-1][1][0]
    for neighbour in connections[aRandomNodeNextToLastCorner]:
        if neighbour in visitedNodes:
            continue
        neighbourCount = visitableNeighboursCount(connections, neighbour, visitedNodes)
        if neighbourCount == 2:
            concentricSquares.append([(neighbour, (-1,-1))])
            visitedNodes.add(neighbour)
            return True
    return False

def findNextBorder(connections, concentricSquares, visitedNodes, sideLength):

    if findNextCorner(connections, concentricSquares, visitedNodes) == False:
        print("Can't find next corner")
        return False

    distanceBetweenCorners = sideLength - 1
    targetNodeCount = 4 * (distanceBetweenCorners)
    while True:
        currentId = concentricSquares[-1][-1][0]
        while len(concentricSquares[-1]) % distanceBetweenCorners != 0:
            for neighbour in connections[currentId]:
                if neighbour in visitedNodes:
                    continue
                neighbourCount = visitableNeighboursCount(connections, neighbour, visitedNodes)
                if neighbourCount == 2 or (neighbourCount == 1 and len(concentricSquares[-1] == (targetNodeCount -1))):
                    concentricSquares[-1].append((neighbour, (-1,-1)))
                    visitedNodes.add(neighbour)
                    currentId = neighbour
                    break
        if len(concentricSquares[-1]) == targetNodeCount:
            return True
        
        cornerFound = False
        for neighbour in connections[currentId]:
            if neighbour in visitedNodes:
                continue
            neighbourCount = visitableNeighboursCount(connections, neighbour, visitedNodes)
            if neighbourCount == 1:
                concentricSquares[-1].append((neighbour, (-1,-1)))
                visitedNodes.add(neighbour)
                currentId = neighbour
                cornerFound = True
                break
        if cornerFound == False:
            print("Cannot find a corner")
            return False
    
def findLastSquareAndCentre(connections, concentricSquares, visitedNodes):
    if findNextCorner(connections, concentricSquares, visitedNodes) == False:
            print("Can't find next corner")
            return False
    newCorner = concentricSquares[-1][0][0]
    aRandomNodeNextToNewCorner= -1 
    for neighbour in connections[newCorner]:
        if visitableNeighboursCount(connections, neighbour, visitedNodes) == 2:
            aRandomNodeNextToNewCorner = neighbour
            break
    if aRandomNodeNextToNewCorner == -1:
        print("Cannot find node next to corner")
        return False
    
    centre = -1

    for neighbour in connections[aRandomNodeNextToNewCorner]:
        if visitableNeighboursCount(connections, neighbour, visitedNodes) == 4:
            centre = neighbour
            concentricSquares.append([(centre, (-1, -1))])
            visitedNodes.add(centre)
            break

    if centre == -1:
        print("Cannot find centre")
        return False

    for neighbour in connections[newCorner]:
        if neighbour not in visitedNodes:
            concentricSquares[-2].append((neighbour, (-1,-1)))
            visitedNodes.add(neighbour)
            return True
    return False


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

    sideLengths = [int(gridSideLengthFloat)]
    concentricSquares = [[]]

    visitedNodes = set()
    if findFirstBorder(connections, concentricSquares, visitedNodes, sideLengths[0]) == False:
        print("Can't find initial border")
        exit()

    numberOfSquares = int(sideLengths[0] / 2) + sideLengths[0] % 2

    while len(concentricSquares) < numberOfSquares:
        nextSideLength = sideLengths[-1] - 2
        sideLengths.append(nextSideLength)
        if nextSideLength != 3:
            if findNextBorder(connections, concentricSquares, visitedNodes, nextSideLength) == False:
                print("Can't find next border")
                exit()
        else:
            if findLastSquareAndCentre(connections, concentricSquares, visitedNodes) == False:
                print("Can't find last square and centre")
                exit()

    knownCoordinates = { 1: (47,30), 2: (29,59), 3:(56,35)}

    print("The centre of the grid is " + str())