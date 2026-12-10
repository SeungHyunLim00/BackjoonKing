# 야구공
# 디버깅 아놔 zip으로 돌렸더니 라운드가 반대로 되어버림
# 1번타자 그거 하는거 그거함
# 만약 시간초과 되면 deque말고 그냥 길이 3짜리 순회하면서 ㄱㄱ
# 바로 시간초과 뜨죠?
# 2차 -> list 빼고 해도
# 메모이제이션 ㄱ

# 야구공
# 디버깅 아놔 zip으로 돌렸더니 라운드가 반대로 되어버림
# 1번타자 그거 하는거 그거함
from collections import Counter

N = int(input())

matrix = []
for _ in range(N):
    matrix.append(list(map(int, input().split())))
matrix = [tuple(lst[::-1]) for lst in zip(*matrix[::-1])]
num1 = matrix[0]

c = dict(Counter(matrix))

poss = []
temp = []
used = {key:0 for key in c.keys()}

def choose(idx):
    if idx == 9:
        poss.append(temp[:])
        return

    if idx == 3:
        temp.append(num1)
        used[num1] += 1
        choose(idx + 1)
        used[num1] -= 1
        temp.pop()
    else:
        for key, val in c.items():
            if idx < 3 and key == num1: # 1번은 4번에 고정
                if used[key] + 1 == val : continue
            if used[key] == val : continue
            used[key] += 1
            temp.append(key)
            choose(idx + 1)
            temp.pop()
            used[key] -= 1

choose(0)

# col 별로 -> 캐시 저장
memo = {}
def inning(col, pt):
    key = (col, pt)
    r = memo.get(key)
    if r is not None:
        return r
    start = pt
    b1 = b2 = b3 = 0
    out = 0
    sc = 0
    while out < 3:
        res = col[pt]
        pt += 1
        if pt == 9 : pt = 0
        if   res == 0: out += 1
        elif res == 1: sc += b3; b3=b2; b2=b1; b1=1
        elif res == 2: sc += b2+b3; b3=b1; b2=1; b1=0
        elif res == 3: sc += b1+b2+b3; b3=1; b2=0; b1=0
        else:          sc += b1+b2+b3+1; b1=b2=b3=0
    memo[(col, start)] = (sc, pt)
    return sc, pt

max_sc = 0
for p in poss: # 선택하는 수
    pt = 0
    sc = 0
    #이닝 시작
    for round in range(N):
        col = (p[0][round], p[1][round], p[2][round], p[3][round], p[4][round],
               p[5][round], p[6][round], p[7][round], p[8][round])
        add, pt = inning(col, pt)   # while 루프를 이 한 줄로 대체
        sc += add
    max_sc = max(max_sc, sc)

print(max_sc)