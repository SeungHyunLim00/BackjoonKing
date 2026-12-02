# 용감한 아리의 동굴 대탈출
# 하라는거 많아서 삼성 기출 느낌
# minor debug :
# 달팽이에서 상대좌표라 음양수 섞여있는데 일반 arr 처럼 함
# 10:30 검증 시작 -> sd 대응 까먹은거 잡아냄 꼼꼼히 보기
# 아 달팽이에서 범위 벗어나도 안멈추는구나 "동굴 밖의 모든 칸"
# 하놔 그러면 (2*N)*(2*M)까지 채워야하는데 .... 50이니 괜찮겠지
# finish 잘 만들어놓고 + - 검사 안함
# 10:46 1차 제출 실패 - 이거 분명 꼼꼼함 테스트임 다시 Read
# 테케 안보고 디버깅해보자
# 1. 아리 move에서 for문 4번 돌때 -1 해준거 : 근데 "4번을 회전하고도" 라고 되어있음
# 5 6
# 0 0 0 0 2 3
# 0 0 0 0 0 0
# 0 0 0 0 0 0
# 0 0 0 0 0 0
# 1 0 0 0 0 0
# 에서 석순 찾는지 검증 - 잘 되는디? 나머지 4개도 잘 됨
# visited로 다 방문하는지 찍어봄 - 잘 됨
# 대애박 4*N*M으로도 다 안될 수도 있구나!!! 정사각형이라
# -> 그 이상 할당하는건 어렵다 미리 table 말고 그냥으로


from collections import deque
DEBUG = False

def myprint(string):
    if not DEBUG : return
    print(f"========={string}========")
    print(f"ari at {sr, sc} dir {sd} | str :{A_str}, dmg {A_dmg}")
    print(f"boss at {br, bc} dir {bd} | str :{B_str}, dmg {B_dmg}")
    for r in range(N):
        for c in range(M):
            if matrix[r][c]: print(" 1", end = " ")
            else:
                if r == sr and c == sc:
                    print(f"A{sd}", end = " ")
                elif r == br and c == bc:
                    print(f"B{bd}", end = " ")
                else:
                    print(f"00", end = " ")

        print()

drdc = [(-1,0), (0,1), (1,0), (0,-1)]
#       상       우       하   좌

N, M = map(int, input().split())
inrange = lambda r, c : bool(0 <= r < N and 0 <= c < M)

sr, sc, br, bc = -1, -1, -1, -1
matrix = []
for r in range(N):
    matrix.append(list(map(int, input().split())))
    for c, val in enumerate(matrix[-1]):
        if val == 2 : sr, sc = r, c; matrix[r][c] = 0
        elif val == 3 : br, bc = r, c; matrix[r][c] = 0

A_str, A_dmg, B_str, B_dmg = map(int, input().split())
sd, bd = -1, -1
for d, (dr, dc) in enumerate(drdc):
    nr, nc = br + dr, bc + dc
    if nr == sr and nc == sc: sd, bd = d, d # 초기 방향

myprint("initial")
for row in matrix: print(*row) if DEBUG else 0

# 전처리. 보스 방향에 따른 상대좌표 table 만들기
# 방향이 윗쪽일때만 구현하고 돌려주자


def finish():
    if A_str <= 0: return -1
    if B_str <= 0 : return 1
    return 0

def bfs(fr, fc, sr, sc, B_dmg):
    q = deque()
    q.append((fr, fc))
    strength = B_dmg
    v = set() # 작을 것 같아서 ma 안만들고 set으로
    v.add((fr, fc))
    while q:
        if strength <= 0: return 0
        for _ in range(len(q)):
            cr, cc = q.popleft()
            if cr == sr and cc == sc:
                return strength
            for dr, dc in drdc:
                nr, nc = cr + dr, cc + dc
                if nr == br and nc == bc: continue
                if (nr, nc) in v: continue
                if not inrange(nr,nc): continue
                if matrix[nr][nc] == 1: continue
                v.add((nr,nc))
                q.append((nr,nc))
        strength -= 1
    return 0

while True:
    # 1. 아리 공격
    B_str -= A_dmg

    myprint("1. ari attack")
    if finish(): break

    # 2. 아리 이동
    save_d = -1
    for plus in range(4):
        dr, dc = drdc[(sd + plus)%4]  #90도 회전
        nr, nc = sr + dr, sc + dc
        if inrange(nr,nc) and matrix[nr][nc] != 1 and not (nr == br and nc == bc):
            save_d = (sd + plus)%4
            sr, sc, sd = nr, nc, save_d
            break
        else:
            A_str -= 1

    myprint("2. ari move")
    if finish(): break


    # 3. 보스 공격

    fr, fc = -1, -1 #석순
    visited = [[0]*M for _ in range(N)]; idx = 1

    cr, cc, cd = br, bc, bd
    cur_d, change, cnt = 0,1, 0
    while idx <= N*M:
        if inrange(cr, cc):
            if matrix[cr][cc] == 1: fr, fc = cr, cc ; break
            idx += 1

        nr, nc = cr + drdc[cd][0], cc + drdc[cd][1]
        cur_d += 1
        if cur_d == change:
            cur_d = 0
            cd = (cd + 1)%4
            cnt +=1
            if cnt == 2:
                cnt = 0
                change += 1
        cr, cc = nr, nc

    # for row in visited:
    #     for val in row:
    #         print(f"{val:2d}", end = " ")
    #     print()

    if fr != -1 : #발견함
        m_atk = bfs(fr, fc, sr, sc, B_dmg)
        print(f"attack in {fr, fc} : {m_atk}") if DEBUG else 0
        A_str -= m_atk

    myprint("3. boss attack")
    if finish(): break

    # 4. 보스 이동

    if save_d !=  -1 : # 아리가 이동 안했다면 bd도 마찬가지 같음
        bd = sd
        br, bc = sr - drdc[save_d][0], sc - drdc[save_d][1]
    myprint("4. boss move") # 여긴 str 달라지는 거 없다

print(f"VICTORY!") if finish() > 0 else print("CAVELIFE...")
