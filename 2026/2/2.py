import os

os.chdir('2026/2')

def star1(input_file):
    f = open(input_file, "r")
    waypoints = ''
    for line in f:
        waypoints = line.strip()

    waypoint_cycle = 'roygbvroygbv'
    answer = 0
    current_waypoint = 'r'
    for waypoint in waypoints:
        distance = 0
        if waypoint == current_waypoint:
            distance = int(len(waypoint_cycle)/2)
        else:
            start_idx = waypoint_cycle.find(current_waypoint)
            end_idx = waypoint_cycle.find(waypoint, start_idx)
            distance = end_idx - start_idx

        print(f"{current_waypoint} to {waypoint} distance {distance}")
        answer += distance
        current_waypoint = waypoint
    
    print("answer 1: " + str(answer))

def star2(input_file):
    f = open(input_file, "r")
    waypoints = ''
    for line in f:
        waypoints = line.strip()

    # for waypoint in waypoints:
    #     if waypoint == 'v': print("yep")

    # i don't have any y

    # maximal path rvobg
    order = {"r": 0, "v": 1, "b": 2, "g": 3, "o": 4}
    sorted_path = sorted(waypoints, key=lambda s: order[s])

    waypoint_cycle = 'roygbvroygbv'
    answer = 0
    current_waypoint = 'r'
    for waypoint in sorted_path:
        distance = 0
        if waypoint == current_waypoint:
            distance = 6
        else:
            start_idx = waypoint_cycle.find(current_waypoint)
            end_idx = waypoint_cycle.find(waypoint, start_idx)
            distance = end_idx - start_idx

        answer += distance
        current_waypoint = waypoint

    # 6441 too low
    print("answer 2: " + str(answer))


star2("2.input")