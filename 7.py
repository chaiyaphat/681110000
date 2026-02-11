name=(input("กรุณาใส่ชื่อ :"))
lname=(input("กรุณาใส่นามสกุล :"))
you=float(input("กรอกคะแนนจิตพิสัย :"))
ren=float(input("กรอกคะแนนมาเรียน :"))
rin=float(input("กรอกคะแนนรายวิชา :"))
run=float(input("กรอกคะแนนบรูณาการ :"))
china=float(input("กรอกคะแนนสอบปลายภาค :"))

coffee=you+ren+rin+run+china
if coffee >=101:
    grade="?"
    status="คะแนนไม่ถูกต้อง"
elif coffee >=80:
     grade="grade a"
     status="ผ่าน"
elif coffee >=75:
     grade="grade b+"
     status="ผ่าน"
elif coffee >=70:
     grade="grade b"
     status="ผ่าน"
elif coffee >=65:
     grade="grade c+"
     status="ผ่าน"
elif coffee >=60:
     grade="grade c"
     status="ผ่าน"
elif coffee >=55:
     grade="grade d+"
     status="ผ่าน"
elif  coffee >54:
      grade="grade d"
      status="ผ่าน"
else:
    coffee >=0
    grade="grade f"
    status="ตก"
print("*"*30)
print("ชื่อ",name,lname)
print(f"คะแนนรวม : {coffee} คะแนน")
print(f"เกรดที่ได้ : { grade}" )
print(f"สถานะ : { status}" )
print("*"*30)



      
