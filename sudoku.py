#m02u02l07
# Sudoku Kontrolü

def checkrow(digs):
    return sorted(list(digs)) == [chr(x + ord('0')) for x in range(1, 10)]

rows = []
for r in range(9):
    row = input("Satır girin: ")
    rows.append(row)

ok = True

for r in range(9):
    if not checkrow(rows[r]):
        ok = False

if ok:
    for c in range(9):
        column = [rows[r][c] for r in range(9)]
        if not checkrow(column):
            ok = False

if ok:
    for r in range(0, 9, 3):
        for c in range(0, 9, 3):
            square = []

            for i in range(r, r + 3):
                for j in range(c, c + 3):
                    square.append(rows[i][j])

            if not checkrow(square):
                ok = False


if ok:
    print("Evet")
else:
    print("Hayır")
