# 십자가 2개 놓기
# 완탐 해도 상관 없겠다
# 시복 2x 10**4 x 7x7
# matrix 안바꾸고 그냥 좌표 계산으로만

from itertools import combinations

drdc = [(1,0), (-1,0), (0,1), (0,-1)]
N, M = map(int, input().split())
max_size = max(N,M) // 2 + 1
cand = []
matrix = []
for r in range(N):
    matrix.append(input()) #list로 해서 바꾸지 않는다
    for c, val in enumerate(matrix[-1]):
        if val == "#":
            cand.append((r,c))

def inrange(r, c, s):
    for dr, dc in drdc:
        cr, cc = r, c
        for _ in range(s):
            nr, nc = cr + dr, cc + dc
            if not ( 0<=nr<N and 0<=nc<M) : return False
            if matrix[nr][nc] == "." : return False
            cr, cc = nr, nc
    return True

def overlap(r1,c1, s1, r2, c2, s2):# 2 입장에서 1이랑 겹침? or 범위 밖? or matrixㄴㄴ?
    #print(f"overlap {r1,c1, s1, r2, c2, s2}") if (r1,c1, s1, r2, c2, s2) == (2,4,1,2,5,1) else 0
    for dr, dc in drdc:
        cr, cc = r2, c2
        #print(f"{cr, r1} -> {c1-s1, cc, c1 + s1}") if (r1,c1, s1, r2, c2, s2) == (2,4,1,2,5,1) else 0
        if cr == r1 and c1 - s1 <= cc <= c1 + s1: return True
        if cc == c1 and r1 - s1 <= cr <= r1 + s1: return True
        for _ in range(s2):
            nr, nc = cr + dr, cc + dc
            if not ( 0<=nr<N and 0<=nc<M) : return True
            if matrix[nr][nc] == "." : return True
            cr, cc = nr, nc
            if cr == r1 and c1 - s1 <= cc <= c1 + s1: return True
            if cc == c1 and r1 - s1 <= cr <= r1 + s1: return True
    return False


ans = 0
size_lst = [i for i in range(max(N,M)//2 + 1)]
for coord1, coord2 in combinations(cand, 2):
    r1, c1 = coord1; r2, c2 = coord2

    for size1 in range(max_size):
        if not inrange(r1, c1, size1): break

        for size2 in range(max_size):
            if overlap(r1,c1, size1, r2, c2, size2): break
            res = (1+4*size1)*(1+4*size2)
            #print(f"here 1:{r1,c1,size1} and 2: {r2,c2,size2} => {res}")
            ans = max(ans, (1+4*size1)*(1+4*size2))

print(ans)