# 정육면체 굴리기
# 20:19 주석설계 시작
# N x M 격자판
# 1x1 정육면체

# 바닥 0 : 주사위 -> 칸 복사
# 바닥 n : 칸 -> 주사위, 칸 = 0됨

dxdy = [0, (0,1),(0,-1),(-1,0),(1,0)]
inrange = lambda x, y : bool(0<=x<N and 0<=y<M)

dice = [ 0, 0, 0, 0, 0, 0]
#       밑  앞 오 왼 뒤  위
def roll(dice, d):
    d0, d1, d2, d3, d4, d5 = dice
    if d == 1:
        return [d2, d1, d5, d0, d4, d3]
    elif d == 2:
        return [d3, d1, d0, d5, d4, d2]
    elif d == 3:
        return [d4, d0, d2, d3, d5, d1]
    elif d ==4:
        return [d1, d5, d2, d3, d0, d4]
    else:
        print("wrong d")

N, M, x, y , K = map(int, input().split())

matrix = []
for _ in range(N):
    matrix.append(list(map(int, input().split())))

orders = list(map(int, input().split()))
assert len(orders) == K, "K가 뭐임"


for order in orders:
    dx, dy = dxdy[order]
    nx, ny = x + dx, y + dy
    if inrange(nx,ny):
        dice = roll(dice, order)
        if matrix[nx][ny]:
            dice[0] = matrix[nx][ny]
            matrix[nx][ny] = 0
        else:
             matrix[nx][ny] = dice[0]
        print(dice[-1])
        x, y = nx, ny
        #print(f"at {}")
