filePath = "RobotProgram.txt"

with open(filePath, "r") as file:
    program = file.read()
    waypointsSequence = ["r", "o", "y", "g", "b", "v"]
    waypointsSequenceLen = len(waypointsSequence)
    waypointsCounts = [0 for _ in waypointsSequence]
    for waypoint in program:
        waypointIndex = waypointsSequence.index(waypoint)
        waypointsCounts[waypointIndex] = waypointsCounts[waypointIndex] + 1

    distanceTravelled = waypointsCounts[0] * waypointsSequenceLen
    lastWaypointIndex = waypointsSequenceLen
    for nextWaypointIndex in range(waypointsSequenceLen - 1, 0, -1):
        if waypointsCounts[nextWaypointIndex] == 0:
            continue
        distanceTravelled = distanceTravelled + (waypointsSequenceLen - lastWaypointIndex + nextWaypointIndex) + (waypointsCounts[nextWaypointIndex] - 1) * waypointsSequenceLen
        lastWaypointIndex = nextWaypointIndex

    print("The distance travelled is  " + str(distanceTravelled))