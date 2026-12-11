# 회전 미로 탐색
# 구상 26분
# 처음에 그냥 회전문제 + 시뮬인줄 알고 헤맴.
# 근데 구역별로 달라지면 bfs에서 최단 보장x -> 구상 다시 엎음
# 구현 44분
# 단위별 테스트(dict, 회전 등등)
# 마이너 디버깅 : 변수 똑같이 써서(sr,sc) 이상한거 들어감
# bfs 탈출 못할때 추가
# 예제 맞 검증 시작
#
from collections import deque

drdc = [(1,0), (-1,0), (0,1), (0,-1)]
K = int(input())
N = 4*K

matrix = []
for r in range(N):
    matrix.append(input())
    for c, val in enumerate(matrix[-1]):
        if val == "S": start = (r, c)

# 구역 dict
group = dict()
g_to_srsc = []
idx = 0
for sr in range(0, N, 4):
    for sc in range(0, N,4):
        g_to_srsc.append((sr, sc))
        for r in range(4):
            for c in range(4):
                group[(sr+r,sc+c)] = idx
        idx += 1

PANS = []

for g in range(idx):
    PANS.append([])
    sr, sc = g_to_srsc[g]
    temp = [row[sc:sc + 4] for row in matrix[sr:sr + 4]]
    for rot in range(4):
        PANS[-1].append(temp[:])
        temp = [list(lst) for lst in zip(*temp[::-1])]


def solve(start):
    def rotrc(r, c):
        sr_, sc_ = g_to_srsc[group[(r, c)]]
        rr, rc = r - sr_, c - sc_
        rr, rc = rc, 3 - rr
        return sr_ + rr, sc_ + rc

    q = deque()
    q.append((start[0], start[1], 0)) # 마지막 rot_num, 절대좌표 기준

    visited = [[[False, False, False, False]for _ in range(N)] for _ in range(N)]
    visited[start[0]][start[1]][0] = True

    dist = 0
    while q:
        #print(f"====at dist {dist}=====")
        for _ in range(len(q)):
            cr, cc, crot = q.popleft()
            cg = group[(cr, cc)]
            csr, csc = g_to_srsc[cg]
            #print(f"{cr, cc} with {crot} in {cg}")
            if PANS[cg][crot][cr - csr][cc - csc] == "E": return dist

            for dr, dc in drdc:
                nr, nc = cr + dr, cc + dc
                if not (0 <= nr < N and 0 <= nc < N): continue

                ng = group[(nr,nc)]
                if cg == ng : # 그룹 내 이동

                    if PANS[cg][crot][nr - csr][nc - csc] == "#": continue # 벽, 이동 못함

                    nrot = (crot + 1)%4
                    nr, nc = rotrc(nr, nc)  # 90도 돌아간 이후 실제 좌표

                    if visited[nr][nc][nrot]: continue # 돌아간거 기준 체크

                    q.append((nr, nc, nrot))
                    visited[nr][nc][nrot] = True

                else: # 다른 구역 이동

                    nsr, nsc = g_to_srsc[ng]
                    if PANS[ng][0][nr - nsr][nc - nsc] == "#": continue # 돌아가기 전 = original matrix로 돌아간다

                    nrot = 1
                    nr, nc = rotrc(nr, nc)
                    if visited[nr][nc][nrot]: continue # 돌아간 후
                    q.append((nr,nc,nrot))
                    visited[nr][nc][nrot] = True

            # 제자리에 남는것도 꼭!!!
            # 벽은 체크 x 그랬으면 못남지
            nrot = (crot + 1) % 4
            nr, nc = rotrc(cr, cc)
            if visited[nr][nc][nrot] : continue
            q.append((nr,nc, nrot))
            visited[nr][nc][nrot] = True

        dist += 1

    return -1

print(solve(start))