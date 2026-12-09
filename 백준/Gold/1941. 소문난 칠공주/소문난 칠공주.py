# 소문난 칠공주
# 구상 + 구현 16분
# 검증....하자 하자 아자
# 1. v 를 pop 하면 중복을 못한다
# 2. 아니 이러면 단방향(중간에 뻗어나가는 모양을 못하자너
# 검증하길 잘했다~~ 건너온 것들에서 보도록 바꿔줌
# state 빼고 필요없어서 r, c 없애줌
# print(f"=================")
# for r in range(5):
#     for c in range(5):
#         if (r, c) in lst:
#             print(matrix[r][c], end=" ")
#         else:
#             print(f".", end=" ")
#     print()
# 11:28 첫제출

c_to_n = dict()
n_to_c = dict()
idx = 0

for r in range(5):
    for c in range(5):
        c_to_n[(r,c)] = idx
        n_to_c[idx] = (r,c)
        idx += 1

matrix = [input() for _ in range(5)]
ans = 0
drdc = [(1,0), (0,1), (-1,0), (0,-1)]
vset = set()

def back(state, choose, Ynum, Snum):
    global  ans

    if choose == 7:
        if Snum > Ynum: ans += 1
        return

    if (7-choose) + Snum < Ynum: return # 가지치기

    for i in range(25):
        if not (state & 1<<i) : continue
        tr, tc = n_to_c[i]
        for dr, dc in drdc:
            nr,nc = tr + dr, tc + dc
            if not (0<=nr<5 and 0<=nc<5): continue
            nbit = 1<<c_to_n[(nr,nc)]
            if state & nbit: continue # 또 선택 금지

            ns = state | nbit
            if ns in vset: continue
            vset.add(ns)

            if matrix[nr][nc] == "Y":
                back(ns, choose + 1, Ynum + 1, Snum)
            else:
                back(ns, choose + 1, Ynum , Snum + 1)


for r in range(5):
    for c in range(5):
        sbit = 1<<c_to_n[(r,c)]
        vset.add(sbit)
        if matrix[r][c] == "Y":
            back(sbit, 1, 1, 0)
        else:
            back(sbit, 1, 0, 1)

print(ans)