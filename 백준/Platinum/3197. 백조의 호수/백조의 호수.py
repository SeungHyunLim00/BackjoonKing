#백조의 호수
# 구상 5분 - 정올에서 유사 풀어봄) 모래성
# 모래성 때는 닿고있는 면이 n이면 녹는건데 얘는 1개라서 더 쉬움
# 1500x1500이라 성을 기준으로 여러번 bfs 하면 시복 터진다
# 물을 기준으로 땅을 보고-> 녹으면 물에 투입 : 전체 1회 bfs
# 몇번째 날에 지녹는지 다른 matrix에 기입
# 최단 = 최선 을 보장하지 않음 -> 다익스트라
# 19:23 예제 3개 맞음. 검증 시작
# 1500x1500 물만 가득한 케이스에서 좀 힘겨워하는데...
# 1500x1500 X만 가득한 케이스는 오히려 괜찮아 함
# 두개를 엮을 수 있을까?  - water을 hq로 쓰기 ... 시도했다가 혹시 시간 터지면 해보기로 함. 될것도 같음
# 1500x1500x 2 ? 대강 bfs 한번 다익 한번인데....
from collections import deque
from heapq import heappop, heappush

INF = int(1e9)
drdc = [(1,0), (-1,0), (0,1), (0,-1)]
N, M = map(int, input().split())
inrange= lambda r, c : bool(0<=r<N and 0<=c<M)

water = deque()
time_ma = [[-1]*M for _ in range(N)] #이자 visited

sr, sc, er, ec = -1,-1,-1,-1
matrix = []
for r in range(N):
    matrix.append(list(input().strip()))
    for c, val in enumerate(matrix[-1]):
        if val == ".":
            water.append((r, c))
            time_ma[r][c] = 0
        elif val == "L":
            water.append((r,c)) # 백조도 아마... 물 위에 있지?
            time_ma[r][c] = 0
            if sr == -1:
                sr, sc = r, c
            else: er, ec = r, c

if len(water) != N*M: # 모든게 물이면 할 필요x
    time = 0
    while water:
        time += 1
        for _ in range(len(water)):
            cr, cc = water.popleft()
            for dr, dc in drdc:
                nr,nc = cr + dr, cc + dc
                if not inrange(nr,nc): continue
                if time_ma[nr][nc] != -1 : continue
                if matrix[nr][nc] == ".": continue
                # 방문x 한 얼음임
                water.append((nr,nc))
                time_ma[nr][nc] = time
                matrix[nr][nc] = "." # 녹이기


# print(f"======timema========")
# for row in time_ma:
#     print(*row)

def solve():
    hq = []
    heappush(hq, (0, sr, sc))

    visited = [[INF]*M for _ in range(N)]
    visited[sr][sc] = 0
    while hq:
        curt, cr, cc = heappop(hq)

        #if visited[cr][cc] < curt: continue # 이거 넣어야하나?
        if cr == er and cc == ec:
            # for row in visited:
            #     for val in row:
            #         if val == INF: print(f"INF", end = " " )
            #         else: print(f"{val:3d}", end= " ")
            #     print()
            return curt
        for dr, dc in drdc:
            nr, nc = cr + dr, cc + dc
            if not inrange(nr,nc): continue

            nxtt = max(curt, time_ma[nr][nc])
            if visited[nr][nc] <= nxtt: continue
            heappush(hq, (nxtt, nr, nc))
            visited[nr][nc] = nxtt

print(solve())
