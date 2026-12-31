
#danial khalili ######### group 6


try:


    students = [
        "Ali - Present\n",
        "Reza - Absent\n",
        "Sara - Present\n",
        "Mina - Present\n"
    ]


    with open("attendance.txt", "w", encoding="utf-8") as file:
        file.writelines(students)

    print("Attendance information saved successfully!")


    with open("attendance.txt", "r", encoding="utf-8") as file:
        content = file.read()


    print("\nAttendance List:")
    print(content)


    student_count = len(content.splitlines())

    print("Total registered students:", student_count)

except FileNotFoundError:
    print("Error: Attendance file was not found!")


