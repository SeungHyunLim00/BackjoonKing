# 펭귄의 하루
# 구상 3분, 구현 15분

from collections import deque
N, M = map(int, input().split())

drdc = [(1,0), (-1,0), (0,1), (0,-1)]
sr, sc, er, ec  = -1, -1, -1, -1

matrix = []
for r in range(N):
    matrix.append(input())# 그냥 string으로 한다
    for c, val in enumerate(matrix[-1]):
        if val == "S": sr, sc = r, c
        elif val == "H": er, ec = r, c

def solve():

    q = deque()
    q.append((sr, sc, 0)) # 마지막은 물고기 잡았는지

    visited = [[[False, False] for _ in range(M)] for _ in range(N)]
    visited[sr][sc][0] = True
    dist = 0
    while q:
        for _ in range(len(q)):
            cr, cc, fish = q.popleft()

            if cr == er and cc == ec and fish:
                return dist
            for dr, dc in drdc:
                nr, nc = cr + dr, cc + dc
                nfish = fish
                if not (0<=nr<N and 0<=nc<M): continue
                val = matrix[nr][nc]
                if  val == "D": continue
                if not fish and val == "F":
                    nfish = 1
                if visited[nr][nc][nfish]: continue
                visited[nr][nc][nfish] = True
                q.append((nr,nc,nfish))

        dist += 1
    return -1

print(solve())

