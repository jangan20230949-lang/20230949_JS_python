infp = None
instr = ""

infp = open("C:/Users/Admin/Documents/D1.txt", "r", encoding="utf-8")

for i in range(3):
    instr = infp.readline()
    print(instr, end="")
infp.close()


outfp = None
outsr = ""

outfp = open("C:/Users/Admin/Documents/D2.txt", "w", encoding="utf-8")

while True:
    outsr = input("내용 입력: ")
    if outsr != "":
        outfp.writelines(outsr + "\n")
    else:
        break






outfp.close()
print("파일에 내용이 저장되었습니다.")