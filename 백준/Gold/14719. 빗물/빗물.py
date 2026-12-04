# 빗물
# 구상 없이 ㄱ
# row 단위로??
# 디버깅 : 가로세로 길이 잘못씀
from collections import deque

N, M = map(int, input().split())

heights = list(map(int, input().split()))

ans = 0
q = deque()
for r in range(1, N+1):
    temp = 0
    q.clear()
    st = 0
    left_close = False
    while True:
        if left_close and heights[st] < r: break
        if heights[st] >= r: left_close = True
        st += 1
        if st >= M: break
    if st >= M: continue
    q.append((st, 1)) # c 위치, 빗물 량

    while q:
        c, amount = q.popleft()
        nc = c + 1
        if nc >= M: continue
        else:
            if amount == 0:  # 벽입니다 계속 진행
                if heights[nc] < r:  # 빗물 더
                    q.append((nc, 1))
                else:  # 벽 만남
                    q.append((nc, 0))
            else:
                if heights[nc] < r: # 빗물 더
                    q.append((nc, amount + 1))
                else: # 벽 만남
                    temp += amount
                    q.append((nc, 0))
    ans += temp
print(ans)

