# 어른 상어 뚜루룻뚜
# 구상 ㄴ 내 디버깅을 테스트한다
# 11:53 ghkrdls
# 또 등호 문제임

def myprint(string):
    return
    print(f"======={string}========")
    for r in range(N):
        for c in range(N):
            val = matrix[r][c]
            if val: print(f"{val[1]}|{val[0]}", end = " ")
            else: print(f"XXX", end = " ")
        print()
    print(*shark_coords[1:])
    print(*shark_dirs[1:])

drdc = [(-1,0), (1,0), (0,-1), (0,1)]

N, M, K = map(int, input().split())

matrix = []
shark_coords = [None]*(M+1)
for r in range(N):
    matrix.append(list(map(int, input().split())))
    for c, val in enumerate(matrix[-1]):
        if val > 0:
            shark_coords[val] = (r,c)
            matrix[r][c] = (K, val) # (시간, 상어num)
shark_dirs = [None] +  list(map(lambda t: int(t)-1, input().split()))

priority = [None]
for num in range(1, M+1):
    priority.append([])
    for _ in range(4):
        priority[-1].append(list(map(lambda t : int(t)-1, input().split())))


dead = 0
for time_ in range(1, 1001):
    new_d = dict()
    for num in range(1, M+1):
        cur_d = shark_dirs[num]
        cr, cc = shark_coords[num]
        if cr == -1: continue
        nor, noc, nod = -1, -1, -1
        myr, myc, myd = -1, -1, -1
        for d in priority[num][cur_d]:
            dr, dc = drdc[d]
            nr, nc = cr + dr, cc + dc
            if not (0<=nr<N and 0<=nc<N) : continue
            if matrix[nr][nc] :
                if matrix[nr][nc][0] < time_ : # 빈칸임
                    if nor == -1:
                        nor, noc, nod = nr, nc, d
                else: # 빈칸 아님
                    if matrix[nr][nc][1] == num :
                        if myr == -1:
                            myr, myc, myd = nr, nc, d
            else:
                if nor == -1:
                    nor, noc, nod = nr, nc, d
        if nor == -1:
            nr, nc, nd = myr, myc, myd
        else:
            nr, nc, nd= nor, noc, nod

        if (nr, nc) in new_d:
            dead += 1
            shark_coords[num] = (-1, -1)
        else:
            new_d[(nr,nc)] = (time_ + K, num)
            shark_dirs[num] = nd

    for key, val in new_d.items():
        shark_coords[val[1]] = key
        matrix[key[0]][key[1]] = val

    myprint(f"time {time_}")
    if dead == M-1:
        print(time_)
        break

else:
    print(-1)