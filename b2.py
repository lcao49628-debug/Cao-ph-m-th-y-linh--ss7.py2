transaction = "  nguyEN vAn a | PYTHON-01 | 15000000 | paid  "


transaction = transaction.strip()

parts = transaction.split("|")

name = parts[0].strip().title()
course = parts[1].strip()
amount = int(parts[2].strip())
status = parts[3].strip().upper()

formatted_amount = f"{amount:,}"

print("Học viên:", name)
print("Khóa học:", course)
print("Số tiền:", formatted_amount, "VND")
print("Trạng thái:", status)