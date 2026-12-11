# 디버깅 연습을 위해 구상 없이 들어가보자
from itertools import product

drdc = [(0,-1), (-1,0), (0,1), (1,0)]

N = int(input())

orig = []
for _ in range(N):
    orig.append(list(map(int, input().split())))


def gravity(d):
    if d == 0: # 왼쪽
        for r in range(N):
            ep = 0
            for c in range(N):
                if matrix[r][c]:
                    if ep != c:
                        matrix[r][c], matrix[r][ep] = matrix[r][ep], matrix[r][c]
                    ep += 1
    elif d == 2: # 오른
        for r in range(N):
            ep = N-1
            for c in range(N-1, -1, -1):
                if matrix[r][c]:
                    if ep != c:
                        matrix[r][c], matrix[r][ep] = matrix[r][ep], matrix[r][c]
                    ep -= 1
    elif d == 1: # 위
        for c in range(N):
            ep = 0
            for r in range(N):
                if matrix[r][c]:
                    if ep != r:
                        matrix[r][c], matrix[ep][c] = matrix[ep][c], matrix[r][c]
                    ep += 1
    elif d == 3: # 아래
        for c in range(N):
            ep = N-1
            for r in range(N-1,-1,-1):
                if matrix[r][c]:
                    if ep != r:
                        matrix[r][c], matrix[ep][c] = matrix[ep][c], matrix[r][c]
                    ep -= 1

def overlap(d):
    if d == 0: # 왼쪽
        for r in range(N):
            new = []
            did = False
            for c in range(N):
                cur = matrix[r][c]
                if did :
                    new.append(cur)
                    did = False
                else:
                    if new:
                        if new[-1] == cur:
                            new.pop()
                            new.append(2*cur)
                            did = True
                            continue
                    new.append(cur)
                    did = False
            matrix[r] = new + [0]*(N - len(new))

    elif d == 2: # 오른
        for r in range(N):
            new = []
            did = False
            for c in range(N-1, -1, -1):
                cur = matrix[r][c]
                if did:
                    new.append(cur)
                    did = False
                else:
                    if new:
                        if new[-1] == cur:
                            new.pop()
                            new.append(2 * cur)
                            did = True
                            continue
                    new.append(cur)
                    did = False
            matrix[r] = [0] * (N - len(new)) + new[::-1]
    elif d == 1: # 위
        for c in range(N):
            new = []
            did = False
            for r in range(N):
                cur = matrix[r][c]
                if did:
                    new.append(cur)
                    did = False
                else:
                    if new:
                        if new[-1] == cur:
                            new.pop()
                            new.append(2 * cur)
                            did = True
                            continue
                    new.append(cur)
                    did = False
            for i in range(N):
                if i >= len(new):
                    matrix[i][c] = 0
                else:
                    matrix[i][c] = new[i]
    elif d == 3: # 아래
        for c in range(N):
            new = []
            did = False
            for r in range(N-1, -1, -1):
                cur = matrix[r][c]
                if did:
                    new.append(cur)
                    did = False
                else:
                    if new:
                        if new[-1] == cur:
                            new.pop()
                            new.append(2 * cur)
                            did = True
                            continue
                    new.append(cur)
                    did = False
            idx = 0
            for i in range(N-1, -1, -1):
                if idx >= len(new):
                    matrix[i][c] = 0
                else:
                    matrix[i][c] = new[idx]
                    idx += 1

def getmax(poss):
    for dir in poss:
        gravity(dir)
        overlap(dir)

    return max(max(row) for row in matrix)
max_b = 0
for poss in product([0,1,2,3], repeat = 5):
    matrix = [lst[:] for lst in orig]
    max_b = max(max_b, getmax(poss))
print(max_b)