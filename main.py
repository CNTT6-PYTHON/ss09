# students = list()
# students = [1, 2, 3, 4, 5]
# students = ["Hữu Tài", 18, 1.78, True]
# print(students[1])
# students.append("Hiển")
# students.insert(2, "Ưng")
# students.extend(["Tú", "Minh"])
# students[1] = "Nghĩa"   
# result = students.remove("Việt")
# result = students.pop(2)
# del students[2]
# students.clear()
# print(result)
# students = ["Sang", "Khương", "Việt"]
# for i in range(0, len(students)):
#     print(f"Sinh viên thứ {i+1}: {students[i]}")
# i = 1
# for item in students:
#     print(f"Sinh viên thứ {i}: {item}")
#     i += 1
# for index, value in enumerate(students, start=1):
#     print(f"Sinh viên thứ {index}: {value}")
# print(students)

#Yêu cầu: Tạo 1 ds sinh viên, Cho người dùng nhập vào sl sv
# Chức năng 1: Nhập vào từng sinh viên (Nhập sv thứ 1: ... )
# Chức năng 2: HIển thị ra từng sinh viên (Sv thứ 1 là: ...
students = []

while True:
    print("=== CHỨC NĂNG ===\n" \
        "1. Nhập vào thông tin sinh viên\n" \
        "2. Hiển thị thông tin sinh viên\n" \
        "3. Thoát\n")
    choice = input("Nhập lựa chọn: ")

    match choice:
        case "1":
            n = int(input("Nhập số lượng sinh viên: "))
            for i in range(n):
                student = input(f"Nhập vào sinh viên thứ {i+1}: ")
                students.append(student)
        case "2":
            for index, value in enumerate(students, start=1):
                print(f"Sinh viên thứ {index} là: {value}")
        case "3":
            break

