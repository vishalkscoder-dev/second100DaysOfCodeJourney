import subprocess
subprocess.run('cls', shell=True)

def carPooling(trips, capacity):
    answer = [0] * 1001

    for people,start,end in trips:
        answer[start] += people
        answer[end] -= people

    passenger = 0

    for num in answer:
        passenger += num

        if passenger > capacity:
            return False

    return True

trips = [[2,1,5],[3,3,7]]
capacity = 4

print(carPooling(trips, capacity))