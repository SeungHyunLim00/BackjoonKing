# 보도블럭 2차
# 0920.20:26 주석설계 시작
# 와 나 이거 어케풀음?
# L 길이 -> 높이 +1
# 다음 ㄴㄴ
# 높이차이 1보다 큰 경우
# L보다 작
# 놓은 곳에 또
# 끝처리가 복잡했던 문제로 기억

DEBUG = False

def check(lst:list):

    past = lst[0]
    same_h = 0
    install_need = False

    for idx, cur in enumerate(lst):
        if DEBUG:
            print(f"at {idx} : past {past} cur {cur} | same_h {same_h} install- {install_need}")
        if past < cur:
            if cur-past>1:
                return 0
            if install_need:
                if same_h < L:
                    return 0
                else:
                    same_h -= L
                    install_need = False

            if same_h < L:
                return 0
            else:
                same_h = 1
        elif past > cur:
            if past - cur>1:
                return 0
            if install_need:
                if same_h < L:
                    return 0
            install_need = True
            same_h = 1
        else:
            same_h += 1
        past = cur

    if install_need:
        if same_h < L:
            return 0
    print(f"True!!") if DEBUG else 0
    return True

N, L = map(int, input().split())
matrix = []
for _ in range(N):
    matrix.append(list(map(int,input().split())))

answer = 0
for x in range(N):
    print(f"row {x} check ") if DEBUG else 0
    answer += check(matrix[x])


for y in range(N):
    print(f"col {y} check ") if DEBUG else 0
    answer += check([row[y] for row in matrix])

print(answer)
