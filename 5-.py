n=int (input(" Input number : "))
if(n%2==0) :
    print(n," is even number\n")
else:
    print(n," is odd numbe\n")

name=(input("กรุณาใส่ชื่อ :"))
lname=(input("กรุณาใส่นามสกุล :"))
ren=float(input("กรอกคะแนนเก็บ :"))
rin=float(input("กรอกคะแนนกลางภาค :"))
run=float(input("กรอกคะแนนปลายภาค :"))

total=ren+rin+run
if total >=80:
    grade="grade a"
    status="ผ่าน"
elif total >=70:
    grade="grade b"
    status="ผ่าน"
elif total >=60:
    grade="grade c"
    status="ผ่าน"
elif total >=50:
    grade="grade d"
    status="ผ่าน"
else:
    grade="grade f"
    status="ตก"
print ("-" *30)
print ("ชื่อ",name,lname)
print ("-" *30)
print (f"คะแนนรวม : { total} คะแนน")
print (f"เกรดที่ได้: { grade }")
print (f"สถานะ: {status}")
print ("-" *30)



