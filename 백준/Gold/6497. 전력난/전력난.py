
from heapq import heappush, heappop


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

while True:
    M, N = map(int, input().split())
  
    if M == 0: break

    totval = 0
    edges = []
    for _ in range(N):
        X, Y, Z = map(int, input().split())
        heappush(edges, (Z, X, Y))
        totval += Z

    reps = [i for i in range(M+1)] # 집 수
    con = 0
    needval = 0
    while True:
        if con == M-1: break # MST 연결

        val, from_, to_ = heappop(edges)

        if union(from_, to_):# 이미 연결 안되어있으면
            needval += val
            con += 1

    print(totval - needval)



