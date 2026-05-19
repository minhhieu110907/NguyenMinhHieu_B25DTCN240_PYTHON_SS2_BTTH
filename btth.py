from datetime import datetime
patient_name = input("Nhập vào tên bệnh nhân: ")
birthday = int(input("NHập vào năm sinh: "))
numberOfSickDays = int(input("Nhập vào số ngày bị bệnh: "))
temperature = float(input("Nhập vào nhiệt độ cơ thể: "))
expense = float(input("Nhập vào chi phí khám: "))
current_year = datetime.now().year


if ( patient_name.strip() == "" or not (1900 <= birthday <= 2026) or numberOfSickDays < 0 or not(30 <= temperature <= 45) or expense < 0 ):
    message = "Lỗi! Dữ liệu không hợp lệ"
    exit()


patient_age = current_year - birthday
total_expense = expense * 1.1

if ( temperature > 38 and numberOfSickDays > 3 ): 
    message = "Nguy hiểm"
elif ( temperature > 38 ):
    message = "Sốt cao"
elif ( temperature > 37.5 ):
    message = "Sốt nhẹ"
else:
    message = "Bình thường"


if (message == "Nguy hiểm"):
    if ( patient_age > 60 ):
        priority = "Cấp cứu"
    else:
        priority = "Ưu tiên cao"
else: 
    priority = "Ưu tiên cao"


expense_evaluate = "Cao" if ( total_expense > 500_000) else "Thấp"

print(f"""
--- KẾT QUẢ ---

Tên: {patient_name}
Tuổi: {patient_age}
Nhiệt độ: {temperature} °C
Số ngày bệnh: {numberOfSickDays}

Tình trạng: {message}
Mức độ ưu tiên: {priority}

Tổng chi phí: {total_expense} VND
Mức chi phí: {expense_evaluate}
""")