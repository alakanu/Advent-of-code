filePath = "RobotProgram.txt"

with open(filePath, "r") as file:
    program = file.read()
    waypointsSequence = ["r", "o", "y", "g", "b", "v"]
    waypointsSequenceLen = len(waypointsSequence)
    distanceTravelled = 0
    previousWaypointIndex = 0
    for nextWaypoint in program:
        nextWaypointIndex = waypointsSequence.index(nextWaypoint)
        nextWaypointIndexForCalc = nextWaypointIndex
        if nextWaypointIndex <= previousWaypointIndex:
            nextWaypointIndexForCalc = nextWaypointIndexForCalc + waypointsSequenceLen            
        distanceTravelled = distanceTravelled + (nextWaypointIndexForCalc - previousWaypointIndex)
        previousWaypointIndex = nextWaypointIndex

    print("The distance travelled is  " + str(distanceTravelled))