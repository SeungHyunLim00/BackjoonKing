# 돌아가는 팔각 의자
# 16:41 주석설계

# 친절하군
# 아 이거 시계태엽이네 그 이상한 태엽??
# 1차(스터디) 때는 deque로 풀었으니 이번에는 포인터로 풀어보겠다

# 동시 결정에 유의
# split x strip
# 17:25

get_L = lambda x : (x-2)%8
get_R = lambda x : (x+2)%8
rot_clock = lambda x: (x-1)%8
rot_c_clock = lambda x: (x+1)%8

def check(num_, orig_dir):
    should_rt = [0,0,0,0]
    should_rt[num_] = orig_dir

    cri_num = num_
    cri_dir = orig_dir
    for _ in range(3):
        nxt = cri_num - 1
        if not (0 <= nxt <=3):
            break
        if eight_seats[nxt][get_R(pointers[nxt])] != eight_seats[cri_num][get_L(pointers[cri_num])]:
            should_rt[nxt] = -cri_dir
            cri_num = nxt
            cri_dir = -cri_dir
        else:
            break


    cri_num = num_
    cri_dir = orig_dir
    for _ in range(3):
        nxt = cri_num + 1
        if not (0 <= nxt <=3):
            break
        if eight_seats[nxt][get_L(pointers[nxt])] != eight_seats[cri_num][get_R(pointers[cri_num])]:
            should_rt[nxt] = -cri_dir
            cri_num = nxt
            cri_dir = -cri_dir
        else:
            break

    return should_rt


eight_seats = []

for _ in range(4):
    eight_seats.append((list(map(int, input().strip()))))
K = int(input())

pointers = [0,0,0,0]
for _ in range(K):
    num, direction = map(int, input().split())

    should_rt = check(num-1, direction)
    for ith, rot_dir in enumerate(should_rt):
        if rot_dir>0:
            pointers[ith] = rot_clock(pointers[ith])
        elif rot_dir<0:
            pointers[ith] = rot_c_clock(pointers[ith])
    # 각 번호, 방향

score = 0
for ith, twelve in enumerate(pointers):
    score += 2**(ith)*eight_seats[ith][pointers[ith]]
print(score)
