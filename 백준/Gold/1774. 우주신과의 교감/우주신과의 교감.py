# 길이가 유클리아디안인지 알려줘야 할거 아냐

from heapq import heappush, heappop
import math

def union(a, b):
    repa = find(a)
    repb = find(b)
    if repa == repb: return False # 이미 연결됨
    reps[repa] = repb
    return True

def find(a):
    if a != reps[a]:
        reps[a] = find(reps[a]) # 압축
        return reps[a]
    else: return a

N, M = map(int, input().split())

getdist = lambda x1, y1, x2, y2 : math.sqrt( (x1-x2)**2 + (y1 - y2)**2)
reps = [i for i in range(N+1)] # 집 수



locs = [None]*(N+1)
for num in range(1,N+1):
    X, Y = map(int, input().split())
    locs[num] = (X,Y)


con = 0
already = set()
for _ in range(M): # 거리 신경 쓸 필요 x
    from_, to_ = map(int, input().split())
    already.add((min(from_, to_), max(from_, to_)))
    if union(from_, to_): con += 1 # 이미 연결됐으면 신경쓸 필요 x

edges = []
for from_ in range(1, N+1):
    for to_ in range(from_ + 1, N+1):
        if (from_, to_) in already: continue
        x1, y1 = locs[from_]
        x2, y2 = locs[to_]
        heappush(edges, (getdist(x1, y1, x2, y2), from_, to_))

needval = 0
#print(edges)
while edges:
    if con == N-1: break # MST 연결

    val, from_, to_ = heappop(edges)

    if union(from_, to_):# 이미 연결 안되어있으면
        needval += val
        con += 1

print(f"{needval:.2f}")