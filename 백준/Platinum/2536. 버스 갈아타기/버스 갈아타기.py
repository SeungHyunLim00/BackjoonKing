# 버스 갈아타기 2트
# 버스가 엄청 많아서... 25*10**6인데 괜찮나...? 흠.. -> for문 두번 아니고 N**2/2로 조합 줄임
# 구상 20분 -
    # 일단 교차점 계산
    # 점 계산 함수로
    # 아 visited 생각 안했다.... 아 뭐.. 최단이니까 막아도 ㄱㅊ을듯??
    # 같은 버스를 탈 일이 있는ㄴ가? ㄴㄴ 없음 -> 막아도 됨
# 구현 20분
    # 구현 중 디버깅 : 교차지점 -> 수직 수평일때 and여야하는데 or로 씀
# 검증 10분
    # 딱 한칸만 교차
    # 한 대의 버스만 ( 타자마자 끝)
    # 최대케이스 함 해보고 시간 안터지면 내자
    # 100000이랑 5000 일때 만들어봄 -> 이게 되나..? 방법이 없을수도
    # 다행히 있네 시간 안 터지는거 보고 제출
# 1차 제출 실패
# 걸리는 부분: visited
# 혹시 내가 더 빠른 길을 가로막고 있다면?

from collections import deque

M, N = map(int, input().split())# 쓸 일 없다
K = int(input())

bus_dict = dict()
lst = []
for _ in range(K):
    b, x1, y1, x2, y2 = map(int, input().split())
    if y1 == y2 : # 가로선이다 0
        lst.append((b, 0, y1, min(x1, x2), max(x1, x2))) #num, type, cri, min, max
    else: # 세로선은 1
        lst.append((b, 1, x1, min(y1, y2), max(y1, y2)))
    bus_dict[b] = [] # 다음,

sx, sy, ex, ey = map(int, input().split())

# 교차점 보기, 갈아탈 수 있는 버스 만들기
def cross(same :bool, cri1, min1, max1, cri2, min2, max2):
    if same: # 같은 수평선 or 수직선
        if cri1 != cri2 : return False
        if min(max1, max2) >= max(min1, min2): return True
    else:
        if min1 <= cri2 <= max1 and min2 <= cri1 <= max2: return True # 여기 and
    return False

q = deque() #시작지점
end = set() # 끝나는 버스
visited = [False]*(K+1)
# num, type, cri, min, max
for i in range(K):
    from_b, from_t, from_cri, from_min, from_max = lst[i]
    for j in range(i+1, K):
        to_b, to_t, to_cri, to_min, to_max = lst[j]
        if cross(from_t==to_t, from_cri, from_min, from_max, to_cri, to_min, to_max):
            # 어우 너무기네
            bus_dict[from_b].append(to_b)
            bus_dict[to_b].append(from_b)
    # 시작점 끝점은 한번만

    if from_t == 0 : # 수평이면 ㅡ
        if from_cri == sy and from_min <= sx <= from_max:
            q.append((from_b, 1)) # 한 번 탐
            visited[from_b] = True
        if from_cri == ey and from_min <= ex <= from_max:
            end.add(from_b)
    else: # 수직이면 |
        if from_cri == sx and from_min <= sy <= from_max:
            q.append((from_b, 1))
            visited[from_b] = True
        if from_cri == ex and from_min <= ey <= from_max:
            end.add(from_b)


while q:
    cbus, many = q.popleft()
    if cbus in end:
        print(many)
        break
    for nxt in bus_dict[cbus]:
        if visited[nxt]: continue
        q.append((nxt, many + 1))
        visited[nxt] = True
