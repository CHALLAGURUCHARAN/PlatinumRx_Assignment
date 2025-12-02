minutes = int(input("Enter minutes: "))

hours = minutes // 60
remaining = minutes % 60

print(f"{minutes} minutes = {hours} hour(s) and {remaining} minute(s)")