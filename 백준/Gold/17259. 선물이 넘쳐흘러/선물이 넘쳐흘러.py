# 선물이 넘쳐 흘러
# 새 선물을 올릴 때에만 레일 가동시켜버림
# matrix 0 0 번 지워야하는데 안지워서 무한 선물
# 예제 2 틀림 - 아 마지막에 나간 애를 지워줘야 함 - 예제 잘 줬네
DEBUG = False
def myprint(string):
    if not DEBUG: return
    print(f"========{string}========")
    forp = [["XXX"]*N for _ in range(N)]
    for r, c, t_ab, t_occ in people:
        forp[r][c] = "P" + str(t_occ)

    for r, row in enumerate(forp):
        for c, val in enumerate(row):
            if matrix[r][c] == 1:
                print(f"1  ", end = " ")
                continue
            print(f"{val:3s}", end = " ")
        print()

drdc = [(1,0), (0,1), (-1,0), (0,-1)] # 3번(좌)는 처음용도, 실제 쓰지 않음

N, P_NUM, PR_NUM = map(int, input().split())

matrix = [[0]*N for _ in range(N)]
cr, cc, cd = 0, 0, 1
rails = [(0,0)]
while (cr, cc) != (N-1, 0):
    dr, dc = drdc[cd]
    nr, nc = cr + dr, cc + dc
    if not (0<=nr<N and 0<=nc<N):
        cd = (cd - 1)%4
    else:
        cr, cc = nr,nc
        rails.append((cr,cc))

people = []
for _ in range(P_NUM):
    r, c, t = map(int, input().split())
    people.append((r, c, t, 0)) # 마지막은 끝나는 시간

p = 0
time = 0
ans = 0
while time < PR_NUM + len(rails) + 4 :
    time += 1

    # 선물 올리기
    matrix[N-1][0] = 0
    for i in range(len(rails)-1, 0, -1): # 1번째까지만
        nr, nc = rails[i]
        r, c = rails[i-1]
        if matrix[r][c]:
            matrix[nr][nc] = 1
            matrix[r][c] = 0 #지우기
    matrix[0][0] = 0
    if p < PR_NUM:
        matrix[0][0] = 1 # 새 선물 올리기
        p += 1

    myprint(f"time {time}")
    # 직원 포장
    for i in range(P_NUM):
        r, c, t_ab, t_occ = people[i]
        if t_occ > time: continue

        for dr, dc in drdc:
            nr, nc = r + dr, c + dc
            if not (0<=nr<N and 0<=nc<N) : continue
            if matrix[nr][nc] : #선물 발견
                print(f"i {i} grasp {nr, nc}") if DEBUG else 0
                matrix[nr][nc] = 0 # 잡음
                people[i] = (r, c, t_ab, time + t_ab) #교체
                ans += 1
                break

    myprint("aft grasp")

print(ans)