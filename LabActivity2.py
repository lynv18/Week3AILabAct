def check_fast_lane(minutes_left, items, teacher_pass):
    if teacher_pass:
        return "Fast lane approved"
    elif minutes_left < 10 and items <= 3:
        return "Fast lane approved"
    else:
        return "Use regular line"

students_in_line = [
    {"name": "Marco", "minutes_left": 8, "items": 2, "teacher_pass": False},
    {"name": "Diane", "minutes_left": 15, "items": 1, "teacher_pass": False},
    {"name": "Kyle", "minutes_left": 5, "items": 6, "teacher_pass": False},
    {"name": "Ella", "minutes_left": 20, "items": 5, "teacher_pass": True},
]

approved_count = 0

for student in students_in_line:
    result = check_fast_lane(student["minutes_left"], student["items"], student["teacher_pass"])
    print(f"{student['name']} - {result}")

    if result == "Fast lane approved":
        approved_count += 1

print("\nTotal approved for fast lane:", approved_count)



# 5.
# "Kailangan ng override condition tulad ng teacher's pass kasi sa totoong buhay, may mga exception talaga sa rules.
# Katulad kay Ella, 20 minutes pa yung natitira sa kanya at 5 items ang bibilhin niya, kaya dapat disqualified siya sa standard rules. 
# Pero dahil may teacher's pass siya, nakapasok pa rin siya sa fast lane. 
# Mahalaga kung saan ilalagay yung check kasi pina-process ni Python ang if-elif mula taas pabaaba.
# Kapag inuna ni Aliah i-check yung time at item limit, mare-reject agad si Ella bago pa man mabasahan ng code na may pass pala siya. 
# Kaya dapat nasa pinakataas talaga yung teacher's pass para gumana nang tama yung exception."