# 로봇 2차 - 구상 없이 들어감
# 최소 명령
# 아니 다익 식으로 해야하는건가??
# 아 가는 길에 1이 있으면 break 해야하는구나
from collections import deque
INF = int(1e9)
N, M = map(int, input().split()) # 누가 세로를 M으로 줘!!!!

drdc = [(0,1), (0,-1), (1,0), (-1,0)]

matrix = []
for _ in range(N):
    matrix.append(list(map(int, input().split())))



sr, sc, sd = map(lambda t: int(t)-1, input().split())
er, ec, ed = map(lambda t: int(t)-1, input().split())
visited = [[[INF, INF, INF, INF] for _ in range(M)] for _ in range(N)]
visited[sr][sc][sd] = 0

#print(f"{sr, sc} and d {sd} => {er, ec} and d {ed}")

q = deque()
q.append((sr, sc, sd)) # 시도횟수
min_ans = int(1e9)

while q:
    cr, cc, cd = q.popleft()
    t = visited[cr][cc][cd]
    nt = t + 1
    #print(f"im at {cr, cc} with d {cd}, trial {t}")
    if cr == er and cc == ec and cd == ed :
        continue

    for d, (dr, dc) in enumerate(drdc):
        if d != cd : # turn만 한다.
            if d == (cd^1): continue # 왼, 오 만 됨 보수관계 ㄴㄴ
            if visited[cr][cc][d] <= nt: continue # cr, cc 임에 주의

            q.append((cr, cc, d))
            visited[cr][cc][d] = nt

        else:# d == cd go K
            for i in range(1, 4):
                nr, nc = cr + dr*i, cc + dc*i
                if not (0<=nr<N and 0<=nc<M): continue
                if matrix[nr][nc]: break
                if visited[nr][nc][cd] <= nt: continue

                #print(f"{cr, cc} -> {nr, nc} : t {t} and nt {nt}")
                q.append((nr,nc, cd))
                visited[nr][nc][cd] = nt

# for row in visited:
#     for val in row:
#         temp = ""
#         for i in range(4):
#             if val[i] == INF: temp += "I"
#             else: temp += str(val[i])
#         print(f"{temp:4s}", end = " ")
#     print()

print(visited[er][ec][ed])