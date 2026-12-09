# 미네랄
# 14:13 시작
# 14:43 1차 제출 실패
# 뭐 확인하려는데 r, c가 왜 index error? len값이 변함
# 아 한칸으로는 cri를 잡으면 안되는구나
# 아 맨아래만 보면 안되는구나
from collections import deque

drdc = [(1,0), (-1,0), (0,1), (0,-1)]
N, M = map(int, input().split())

matrix = []
for _ in range(N): matrix.append(list(input().strip()))


_ = int(input()) # 안씀

hs = list(map(int, input().split()))

q = deque()
for i, h in enumerate(hs):
    crush = False
    if i % 2 == 0: # 왼->오
        for c in range(M):
            if matrix[N-h][c] == "x":
                matrix[N-h][c] = "."
                crush = True
                break
    else: # 오-> 왼
        for c in range(M-1, -1, -1):
            if matrix[N-h][c] == "x":
                matrix[N-h][c] = "."
                crush = True
                break
    # print(f"=========aft crush===========")
    # for row in matrix: print(''.join(row))

    if not crush: continue

    v = [[0]*M for _ in range(N)]
    save = []
    for r in range(N):
        for c in range(M):
            if matrix[r][c] == "." or v[r][c]: continue
            temp = []
            q.append((r,c))
            v[r][c] = 1
            while q:
                cr, cc = q.popleft()
                temp.append((cr,cc))

                for dr, dc in drdc:
                    nr, nc = cr+ dr, cc + dc
                    if not (0<=nr<N and 0<=nc<M): continue
                    if v[nr][nc] : continue
                    if matrix[nr][nc] == "x":
                        q.append((nr,nc))
                        v[nr][nc] = 1
            temp.sort(reverse= True)
            if temp[0][0] == N-1 : continue  #땅에 붙어있다
            else:
                save = temp
                break
        if save: break

    if save:
        for r, c in temp: matrix[r][c] = "."
        plus = 0
        rel_r = None
        while True:
            plus += 1
            for r,c in temp:
                if r + plus == N: rel_r = plus -1 ; break
                if matrix[r + plus][c] == "x":rel_r = plus -1 ; break
            if rel_r: break

        for r, c in temp:
            matrix[r + rel_r][c] = "x"

#print(f"=========ans===========")
for row in matrix: print(''.join(row))