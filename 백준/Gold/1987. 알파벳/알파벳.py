# 알파벳
from collections import deque
INF = int(1e9)
N, M = map(int, input().split())
matrix = []
for _ in range(N):
    matrix.append(input())

drdc = [(1,0), (-1,0), (0,1), (0,-1)]
trans = {chr(65+i):i for i in range(26)}

q = deque()
ss = 1<<trans[matrix[0][0]]
q.append((0,0,ss))
v = set()
v.add((0,0,ss))
maxval = 1
while q:
    cr, cc, cs = q.popleft()
    maxval = max(maxval, cs.bit_count())
    for dr, dc in drdc:
        nr, nc = cr + dr, cc + dc
        if not (0<=nr<N and 0<=nc<M): continue
        val = 1<<trans[matrix[nr][nc]]
        if cs & val : continue
        ns = cs | val
        temp = (nr, nc, ns)
        if temp in v: continue
        q.append(temp)
        v.add(temp)

print(maxval)