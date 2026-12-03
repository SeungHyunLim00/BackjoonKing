# 어항정리
# zip 잘못 ([::-1]) 빼먹
# 물고기 교류에 4방으로 해서 2배
#
# print(f"bef step2")
# for r in range(max_r):
#     for c in range(max_c):
#         if matrix[r][c] == -1:
#             print(f"00", end=" ")
#         else:
#             print(f"{lst[matrix[r][c]]:2d}", end=" ")
#     print()

drdc = [(1,0), (0,1)]
N, K = map(int, input().split())
lst = list(map(int, input().split()))

# 미리 구해놓기
def prepare():
    up = []
    down = [i for i in range(N)]
    leng, cnt  = 1, 0

    while True:
        move = down[:leng]
        up.append(move)
        if len(down[leng:])  < len(up): break
        down = down[leng:]
        up = [list(lst) for lst in zip(*up[::-1])]
        cnt += 1
        if cnt == 2: leng +=1 ; cnt = 0

    up.pop() # 다시 되돌림
    max_c = len(down)
    matrix = []
    for r in range(len(up)):
        matrix.append([])
        for c in range(max_c):
            if c >= len(up[r]):
                matrix[-1].append(-1)
            else:
                matrix[-1].append(up[r][c])
    matrix.append(down)

    # 4번 접는것도 미리\
    idxs = [i for i in range(N)]
    up = idxs[:N // 2][::-1]
    down = idxs[N // 2:]
    nup = [up[:N // 4], down[:N // 4]]
    nup = [list(l) for l in zip(*nup[::-1])]
    nup = [list(l) for l in zip(*nup[::-1])]
    ndown = [up[N//4:], down[N//4:]]
    matrix2 = nup + ndown


    return matrix, matrix2

def diffusion(in_ma, lst):
    add = [0] * N
    max_r, max_c = len(in_ma), len(in_ma[0])

    for r in range(max_r):
        for c in range(max_c):
            if in_ma[r][c] == -1: continue # 빈칸
            idx1 = in_ma[r][c]
            val1 = lst[idx1]
            for dr, dc in drdc:
                nr,nc = r + dr, c + dc
                if not (0<=nr<max_r and 0<=nc<max_c): continue
                if in_ma[nr][nc] == -1:
                    continue
                idx2 = in_ma[nr][nc]
                val2 = lst[idx2]
                if val1 > val2:
                    d = (val1 - val2)//5
                    if d > 0:
                        add[idx2] += d
                        add[idx1] -= d
                else:
                    d = (val2 - val1)//5
                    if d > 0:
                        add[idx1] += d
                        add[idx2] -= d
    for i, val in enumerate(add):
        lst[i] += val

def make_new_lst(in_ma, lst):
    max_r, max_c = len(in_ma), len(in_ma[0])
    new_lst = []
    for c in range(max_c):
        for r in range(max_r-1, -1, -1):
            if in_ma[r][c] == -1: continue
            new_lst.append(lst[in_ma[r][c]])
    return new_lst

def check():
    if max(lst) - min(lst) <= K:  return True
    return False

matrix1, matrix2 = prepare()

cnt = 0
while True:
    if check(): break

    cnt += 1
    # 1. 물고기넣기
    min_val = min(lst)
    for i in range(len(lst)):
        if lst[i] == min_val:
            lst[i] += 1

    #2. 쌓기
    diffusion(matrix1, lst)
    lst = make_new_lst(matrix1, lst)

    # 접기
    diffusion(matrix2, lst)
    lst = make_new_lst(matrix2, lst)

print(cnt)