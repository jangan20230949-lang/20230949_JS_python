
infp,outfp = None, None
instr, outstr = "", ""

i = 0
secu = 0

secuYN = input("1. 암호화 2. 암호 해독 중 선택 : ")
infname = input("입력 파일명 : ")
outfname = input("출력 파일명 : ")

if secuYN == "1":
    secu = 100
elif secuYN == "2":
    secu = -100

infp = open(infname, "r", encoding="utf-8")
outfp = open(outfname, "w", encoding="utf-8")

while True:
    instr = infp.readline()
    if not instr:
        break

    outstr = ""
    for i in range(0, len(instr)):
        ch = instr[i]
        chnum = ord(ch)

        chnum = chnum + secu
        ch2 = chr(chnum)
        outstr = outstr + ch2

    outfp.write(outstr)

outfp.close()
infp.close()
print('%s --> %s 변환 완료' % (infname, outfname)) 