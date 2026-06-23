# string Method
call__sing = "  Jirasak  11"
message = "Hello, My name is Jirasak"

# การจัดการ White space
clean_call__sing = call__sing.strip()
print(clean_call__sing)

# การเปลี่ยนตัวพิมพ์
upper_call__sing = call__sing.upper()
lower_call__sing = call__sing.lower()
print(upper_call__sing)
print(lower_call__sing)

# ตรวจสอบข้อความ
if "Jirasak" in message:
    print("มีข้อความซ้อนอยู่")