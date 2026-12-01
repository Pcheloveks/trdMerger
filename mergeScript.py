from pathlib import Path
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4, landscape
import re
    
outputname = input()
inputPath = input()
teamName = input()
bannedDirectories = input().split()
bannedFiles = input().split()

height, width = landscape(A4)
pdf = canvas.Canvas(outputname, pagesize=(height, width))

teamName = "   " + teamName
teamNameSize = 10

pageNumber = 1

fontSize = 9

spaceInTop = 20
spaceBeatweanLines = 2
font = "Helvetica"

ptr = [width - spaceInTop, 0]

codeKeyWords = [
"int",
"struct",
"class",
"return",
"using",
"typedef",
"public",
"private",
"if",
"else",
"for",
"while",
"do",
"void",
"auto",
"const",
"vector",
"bool",
"pair"
]

def drawSeparationLines() :
    pdf.line(height / 3, 0, height / 3, width - 1)
    pdf.line(2 * height / 3, 0, 2 * height / 3, width - 1)

def drawStringInPtr(line, size = fontSize, bold = False, codeMode = False) :
    global ptr
    global pageNumber

    if ptr[0] - size - spaceBeatweanLines < 0 :
        ptr[0] = width - spaceInTop
        ptr[1] = ptr[1] + 1
        if ptr[1] == 3 :
            pdf.showPage()

            drawSeparationLines()

            pageNumber = pageNumber + 1

            pdf.setFont(font, fontSize)
            pdf.drawString(0, width - teamNameSize - spaceBeatweanLines, teamName)
            pdf.drawString(height - fontSize * len(str(pageNumber)), width - teamNameSize - spaceBeatweanLines, str(pageNumber))

            ptr[1] = 0

    ptr[0] = ptr[0] - size - spaceBeatweanLines

    text = pdf.beginText(ptr[1] * height / 3, ptr[0])

    for word in re.findall(r"\w+|\s+|[^\w\s]", line):
        if bold or ((word in codeKeyWords) and codeMode): 
            text.setFont(font + "-Bold", size)
        else :
            text.setFont(font, size)
        text.textOut(word)

    pdf.drawText(text)

drawSeparationLines()

pdf.setFont(font, fontSize)
pdf.drawString(0, width - teamNameSize - spaceBeatweanLines, teamName)
pdf.drawString(height - fontSize * len(str(pageNumber)), width - teamNameSize - spaceBeatweanLines, str(pageNumber))

directoryNumber = 1

for directory in Path(inputPath).iterdir() :
    if not directory.is_dir() : break
    if directory.name in bannedDirectories : continue

    print("procesing directory: " + directory.name)
    drawStringInPtr(str(directoryNumber) + " " + directory.name, 20, True)

    fileNumber = 1

    for file in Path(inputPath + "/" + directory.name).iterdir() :
        if not file.is_file() : break
        if file.name in bannedFiles : continue

        print("\tprocesoing file: " + file.name)

        drawStringInPtr(str(directoryNumber) + "." + str(fileNumber) + " " + file.name, 12, True)

        with file.open("r") as f:
            currType = "Ignore"
            for line in f :
                line = line.rstrip("\n")

                if line == "// === Code ===" : 
                    currType = "Code"
                    continue
                if line == "// === Description ===" :
                    currType = "Description"
                    continue
                if line == "// === Dependencies ===" :
                    currType = "Dependencies"
                    continue
                if line == "// === Sources ===" :
                    currType = "Ignore"
                    continue
                
                if currType != "Ignore" :
                    if line == "" : continue

                    if line[0] == '/':
                        line = line[3:]

                    if currType == "Description" :
                        line = "Desription: " + line
                        currType = "Write"
                    if currType == "Dependencies" :
                        line = "Dependencies: " + line
                        currType = "Write"

                    if currType == "Write" : 
                        drawStringInPtr(line)
                    elif currType == "Code" :
                        drawStringInPtr(line, 10, False, True)
                        

        fileNumber = fileNumber + 1

    directoryNumber = directoryNumber + 1


pdf.save()