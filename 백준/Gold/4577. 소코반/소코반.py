# 소코반 리트 11:25 독해 시작

# padding해줘서 범위 x
# 11:44 구현완성 -아놔 왜 거깄냐-> 플레이어 좌표
# 아 '그 즉시 끝난다'


def myprint():
    for r, row in enumerate(matrix):
        for c, val in enumerate(row):
            if r == pr and c == pc:
                if val == ".":
                    print(f"w", end="")
                elif val == "+":
                    print(f"W", end="")
                else:
                    print(f"somethingwrong {r, c}")
            else:
                print(f"{val}", end="")
        print()
def check_finish():
    if sum(row.count("b") for row in matrix) == 0: return True
    else: return False

testcase = 0
while True:
    testcase += 1
    R, C = map(int, input().split())
    if R == 0: break
    matrix = []
    for _ in range(R):
        matrix.append(list(input().strip()))

    pr, pc = -1, -1
    for r, row in enumerate(matrix):
        for c, val in enumerate(row):
            if val == "w":
                pr, pc = r, c
                matrix[pr][pc] = "."
            elif val == "W":
                pr, pc = r, c
                matrix[pr][pc] = "+"

    drdc = {"U":(-1,0), "L":(0,-1), "R":(0,1), "D":(1,0)}
    ORDERS = list(input().strip())

    Flag = False
    for ord in ORDERS:

        dr, dc = drdc[ord]

        nr, nc = pr + dr, pc + dc
        nnr, nnc = nr + dr, nc + dc
        nval= matrix[nr][nc]
        nnval = matrix[nnr][nnc] if 0<=nnr<R and 0<=nnc<C else "#"

        if nval == "#":
            continue
        elif nval == "B":
            if nnval == "#" or nnval.lower() == "b":
                continue
            elif nnval == "+":
                matrix[nnr][nnc], matrix[nr][nc]  = matrix[nr][nc], matrix[nnr][nnc]
            elif nnval == ".":
                matrix[nr][nc] = "+"
                matrix[nnr][nnc] = "b"
        elif nval == "b":
            if nnval == "#" or nnval.lower() == "b":
                continue
            elif nnval == "+":
                matrix[nr][nc] = "."
                matrix[nnr][nnc] = "B"
                if check_finish():
                    Flag = True
                    pr, pc = nr,nc
                    break
            elif nnval == ".":
                matrix[nnr][nnc], matrix[nr][nc] = matrix[nr][nc], matrix[nnr][nnc]

        pr, pc = nr, nc # .이나 + 는 어차피 여기 포함
    print(f"Game {testcase}:", end= " ")
    print("complete") if Flag or check_finish() else print("incomplete")
    myprint()