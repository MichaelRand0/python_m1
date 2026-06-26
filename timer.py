import time
import subprocess
import platform

time_value = int(input("Enter the time in seconds: "))

def clear():
    command = "cls" if platform.system() == "Windows" else "clear"
    subprocess.run(command, shell=True)

def format_time(seconds: int) -> str:
    hours = seconds // 3600
    minutes = (seconds % 3600) // 60
    seconds = seconds % 60

    return f"{hours:02}:{minutes:02}:{seconds:02}"

for x in reversed(range(1, time_value + 1)):
    clear()
    print(format_time(x))
    time.sleep(1)

clear()
print("Time is up!")