
import bisect
import math

filePath = "CratesIDs.txt"

def getFirstTopThree(IDs):
    i = 0
    topThree = []
    IDCount = len(IDs)
    while len(topThree) < 3 and i < IDCount:
        alreadyTopThree = False
        ID = int(IDs[i])
        for j in range(0, len(topThree)):
            if topThree[j][0] == ID:
                newCount = topThree[j][1] + 1
                topThree[j] = (topThree[j][0], newCount)
                alreadyTopThree = True
        if alreadyTopThree == False:
            topThree.append((ID, 1))
        i = i+1
    return topThree

def updateTopThree(topThree, sortedIDs, newCandidate):
    alreadyTopThree = False
    for i in range(0, len(topThree)):
        if topThree[i][0] == newCandidate[0]:
            newCount = topThree[i][1] + 1
            topThree[i] = (topThree[i][0], newCount)
            topThree.sort(key=lambda x : x[1])
            for ID in sortedIDs:
                if ID in topThree:
                    continue 
                if ID[1] < topThree[-1][1]:
                    topThree[-1] = ID
                    break
            alreadyTopThree = True
            break
    if alreadyTopThree == False:
        for i in range(0, len(topThree)):
            if topThree[i][1] > newCandidate[1]:
                topThree.insert(i, (newCandidate[0], newCandidate[1]))
                if len(topThree) > 3:
                    topThree.pop()
                break
        

with open(filePath, "r") as file:
    fileContent = file.read()
    IDs = fileContent.splitlines()
    IDCount= len(IDs)

    if IDCount == 0:
        print("Empty list")
        quit()

    if IDCount <= 3:
        print("Result is 1")
        quit()    

    topThree = getFirstTopThree(IDs)
    sortedIDCounts = topThree.copy()
    sortedIDCounts.sort(key=lambda x : x[0])
    startIndex = sum([x[1] for x in topThree])

    for ID in IDs[startIndex:]:
        IDnum = int(ID)
        insertIdx = bisect.bisect_left(sortedIDCounts, IDnum, key=lambda x : x[0])
        if insertIdx >= len(sortedIDCounts):
            sortedIDCounts.append((IDnum, 1))
        else:
            if sortedIDCounts[insertIdx][0] == IDnum:
                newCount = sortedIDCounts[insertIdx][1] + 1
                sortedIDCounts[insertIdx] = (sortedIDCounts[insertIdx][0], newCount)
            else:
                sortedIDCounts.insert(insertIdx, (IDnum, 1))
        updateTopThree(topThree, sortedIDCounts, sortedIDCounts[insertIdx])

    print("The result is " + str(math.prod([x[0] for x in topThree])))