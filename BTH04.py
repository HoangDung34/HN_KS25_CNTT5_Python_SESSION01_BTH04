student_name = input("Nhập họ tên: ")
student_age = int(input("Nhập tuổi: "))
average_score = float(input("Nhập điểm trung bình: "))

bonus_score = average_score + 0.5

print(f"Tên sinh viên: {student_name}")
print(f"Tuổi: {student_age}")
print(f"Điểm trung bình: {average_score}")
print(f"Điểm sau thưởng: {bonus_score}")

print(type(student_name))
print(type(student_age))
print(type(average_score))
print(type(bonus_score))