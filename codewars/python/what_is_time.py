""" 
Basically the goal is to implement the reflection in the clock

+ So if i see 12.22 i know it is 11:38
+ If i see 5:25 -> 6:35
"""
def what_is_time(time_in_mirror):
    hr, mins = map(int, time_in_mirror.split(":"))
    mirrored = (hr % 12) * 60 + mins  # conversion to minutes past 12 o'clock
    real = (720 - mirrored) % 720 # reflection across the 12-6 line
    h, m = divmod(real, 60)

    return f"{h or 12:02d}:{m:02d}"


if __name__ == "__main__":
    print(what_is_time("11:59"))


