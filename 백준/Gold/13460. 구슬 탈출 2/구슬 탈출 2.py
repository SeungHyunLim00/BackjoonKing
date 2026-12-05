#2개의 사탕
# 구상 10분 21:16 ~ 21:26

# 1차때 backtrack으로 엄청 고생 -> 5트?
# 2차풀이 bfs로 빠르게 풀었기에
# 3차는 다시 backtrack으로 해보겠다(설욕전)
# 1차때 힘들었던, 이전좌표 -> 이후 좌표 중 er, ec 판단(정신차리고 범위 판단)
# 구현 30분 21:26 ~ 20:00 
# 디버깅 4분 
# 검증 10분 : continue가 아니라 return 해버림(다른 방향 보기)


N, M = map(int, input().split())

# 벽으로 감싸져 있어 range 판단 불필요
drdc = [(-1,0), (0,1), (1,0), (0,-1)]

rr, rc, br, bc, er, ec = -1,-1,-1,-1, -1, -1
matrix = []
for r in range(N):
    matrix.append(list(input().strip()))
    for c, val in enumerate(matrix[-1]):
        if val == "R":
            rr, rc = r, c
            matrix[r][c] = "."
        elif val == "B":
            br, bc = r, c
            matrix[r][c] = "."
        elif val == "O":
            er, ec = r, c
            matrix[r][c] = "." # 굳이 할 필요 없지만 어차피 좌표로 판단

moving = [[[] for _ in range(M)] for _ in range(N)] # NxM matrix
# 각 좌표에서 상 우 하 좌 순으로 이동했을 때 가는 곳 미리 저장
# 100 x 4 라 충분

for r in range(N):
    for c in range(M):
        if matrix[r][c] == "#":
            continue
        # .에 대해서만
        for dr, dc in drdc:
            cr, cc = r, c
            while True:
                nr, nc = cr + dr, cc + dc
                if matrix[nr][nc] == "#":
                    break
                else:
                    cr, cc = nr, nc
            moving[r][c].append((cr, cc))

# 체크
# testr = 1
# testc = 2
# for i in range(4):
#     print(f"{debug[i]} {moving[testr][testc][i]}")
# print(f"Red {rr, rc} \n Blue {br, bc} \n End {er, ec}")

def passExit(pr, pc, npr, npc, d):
    if d % 2 == 0: # 만약 틀리면 여기 분리, 등호 점검
        if npc != ec: return False
        if min(npr, pr) <= er <= max(npr, pr): return True
        else : return False
    else:
        if npr != er: return False
        if min(pc, npc) <= ec <= max(pc, npc): return True
        else : return False

min_trial = 11
def backtrack(rr, rc, br, bc, depth):
    global min_trial

    if depth > 10:
        return
    if depth > min_trial: # 가지치기
        return min_trial

    for d in range(4):

        nrr, nrc = moving[rr][rc][d]
        nbr, nbc = moving[br][bc][d]

        #print(f"here {debug[d]} : {rr, rc} -> {nrr, nrc} {br, bc} -> {nbr, nbc}")
        if nrr == nbr and nrc == nbc: #겹침 = 둘중 상호관계 판단
            if passExit(br, bc, nbr, nbc, d): # 빨간사탕 통과 이후 파란사탕 통과
                continue #이거 디버깅
            if d == 0:
                if rr < br: nbr += 1  # 빨 위였다
                else: nrr += 1
            elif d == 1:
                if rc < bc : nrc -= 1
                else: nbc -= 1
            elif d == 2:
                if rr < br : nrr -= 1
                else: nbr -= 1
            elif d == 3:
                if rc < bc : nbc += 1
                else :  nrc += 1
            # 최종 좌표

        # 출구 지나쳤는지 판단
        red_pass = passExit(rr, rc, nrr, nrc, d)
        blue_pass = passExit(br, bc, nbr, nbc, d)

        if red_pass and not blue_pass:
            min_trial = min(min_trial, depth + 1) # 이번 시도횟수 더해주기
            return # 얜 return 맞음. 다른 방향 할 필요x 어차피 depth 같음
        elif blue_pass:
            continue # 다른 방향도 봐줘야함
        else:
            backtrack(nrr, nrc, nbr, nbc, depth + 1)
 
backtrack(rr, rc, br, bc, 0)
print(min_trial) if min_trial < 11 else print(-1)



