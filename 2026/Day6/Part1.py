filePath = "LightConnections.txt"

import math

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

    distanceFromCentre = int(gridSideLengthFloat / 2)

    borderNodes = []

    excludedNodes = set()

    for id, neighbours in connections.items():
        neighbourCount = len(neighbours)
        if neighbourCount == 3:
            borderNodes.append(id)
        if neighbourCount == 2:
            excludedNodes.add(id)

    excludedNodes.update(borderNodes)

    for _ in range(0, distanceFromCentre):
        newBorderNodes = []
        for node in borderNodes:
            for neighbour in connections[node]:
                if neighbour in excludedNodes or neighbour in newBorderNodes:
                    continue
                newBorderNodes.append(neighbour)
        borderNodes = newBorderNodes
        excludedNodes.update(newBorderNodes)

    print("The centre of the grid is " + str(borderNodes[0]))