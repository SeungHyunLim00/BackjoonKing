V, E = map(int, input().split())

from heapq import heappush, heappop


def union(a, b):
    repa = find(a)
    repb = find(b)
    if repa == repb: return False # 이미 연결됨
    reps[repa] = repb # 여기도
    return True

def find(a):
    if a != reps[a]:
        reps[a] = find(reps[a]) # 압축
        return reps[a]
    else: return a

edges = []
for _ in range(E):
    A, B, C = map(int, input().split())
    heappush(edges, (C, A, B))

reps = [i for i in range(V+1)]
con = 0
totval = 0
while True:
    if con == V-1: break # MST 연결

    val, from_, to_ = heappop(edges)

    if union(from_, to_):# 이미 연결 안되어있으면
        totval += val
        con += 1

print(totval)



