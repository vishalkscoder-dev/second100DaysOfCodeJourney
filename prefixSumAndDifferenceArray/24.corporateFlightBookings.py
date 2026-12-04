import subprocess
subprocess.run('cls', shell=True)

def flightBookings(bookings, n):
    answer = [0] * (n+1)

    for first, last, seats in bookings:
        answer[first - 1] += seats
        answer[last] -= seats

    for i in range(1,n):
        answer[i] += answer[i-1]

    return answer[:n]


bookings = [[1,2,10],[2,3,20],[2,5,25]]
n = 5

print(flightBookings(bookings, n))