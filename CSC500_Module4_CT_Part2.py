
current_time = int(input("Please enter current time (0-23): "))
wait_hours = int(input("Please enter hours to wait: "))

alarm_time = (current_time + wait_hours) % 24

# AM / PM 구분
if alarm_time == 0:
    display_time = 12
    period = "AM"
elif alarm_time < 12:
    display_time = alarm_time
    period = "AM"
elif alarm_time == 12:
    display_time = 12
    period = "PM"
else:
    display_time = alarm_time - 12
    period = "PM"

print("Alarm time (24-hour format):", alarm_time)
print("Alarm time (12-hour format):", display_time, period)
