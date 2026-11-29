import subprocess
subprocess.run('cls', shell=True)

def largestAltitude(gain):
    altitude = 0
    highest = 0

    for g in gain:
        altitude += g

        highest = max(altitude, highest)

    return highest

gain = [-5,1,5,0,-7]
print(largestAltitude(gain))