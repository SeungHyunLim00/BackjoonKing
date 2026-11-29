#청소년상어

#뭐여 무슨 그 이상한 체스? 그거같네 근데 그건 백트였는데 이건 1초임?
# 똑같자나
# 아 direction 오염돼서

drs = [-1,-1,0,1,1,1,0,-1]
dcs = [0,-1,-1,-1,0,1,1,1]
trans = { num:val for num, val in enumerate(list("↑, ↖, ←, ↙, ↓, ↘, →, ↗".split(", ")))}

def myprint(string, in_ma, in_info):
    return
    print(f"===={string}=====")
    for row in in_ma:
        for val in row:
            if 0< val:
                print(f"{val}|{trans[in_info[val][2]]}", end = " ")
            else:
                print("000", end = " ")
        print()

def move(in_ma, sr, sc, in_info):

    new_ma = [lst[:] for lst in in_ma]
    new_info = in_info[:]

    for num in range(1, 17):
        r, c, d = new_info[num]
        if new_ma[r][c] != num: continue

        for _ in range(8):
            dr, dc = drs[d], dcs[d]
            nr, nc = r + dr, c + dc
            if (0<=nr<4 and 0<=nc<4) and  not (nr == sr and nc == sc):
                break
            else:
                d = (d + 1)%8
        else:
            continue
        new_info[num] = (nr, nc, d)

        there = new_ma[nr][nc] # 숫자값

        new_ma[r][c], new_ma[nr][nc] = new_ma[nr][nc], new_ma[r][c]
        if there:
            _, _, itsd = new_info[there]
            new_info[there] = (r,c, itsd)

    return new_ma, new_info


def back(sr, sc, sd, sum_, in_ma, in_info):
    global max_sum
    #print(f"======={sr, sc, trans[sd]} sum : {sum_} =======")
    myprint("bef move", in_ma, in_info)
    aft_ma, aft_info = move(in_ma, sr, sc, in_info)
    myprint(f"aft move", aft_ma, aft_info)

    dr, dc = drs[sd], dcs[sd]
    cnt = 0
    for i in range(1, 4):
        nr, nc = sr + dr*i, sc + dc*i
        if not (0<=nr<4 and 0<=nc<4): break
        nxt = aft_ma[nr][nc]
        if not nxt: continue
        cnt += 1
        aft_ma[nr][nc] = 0
        #print(f"shark ate {nxt}, at {nr, nc}")
        #print(f"dir become {trans[aft_info[nxt][2]]}")
        back(nr, nc, aft_info[nxt][2], sum_+ nxt, aft_ma, aft_info)
        aft_ma[nr][nc] = nxt

    if cnt == 0:
        max_sum = max(max_sum, sum_)


matrix = [[0]*4 for _ in range(4)]
infos =  [None]*17

for r in range(4):
    lst = list(map(int, input().split()))
    for c in range(0, 8, 2):
        num, dirs = lst[c], lst[c+1]
        matrix[r][c//2] = num
        infos[num] = (r, c//2, dirs - 1)

sval = matrix[0][0]
sr, sc, sd = 0,0, infos[matrix[0][0]][2]
matrix[0][0] = 0
max_sum = 0
back(sr, sc, sd, sval, matrix, infos)

print(max_sum)
