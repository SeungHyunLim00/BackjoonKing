# 할로윈의 양아치
# 친구 = bidirectional
# 유니온 파인드 - root를 size와 - 로 구분해보자
# 잠만 size가 큰쪽에 붙였나 작은 쪽에 붙였나?? 큰쪽이었던 듯
# 구상 10분
# idx와 size 조심하기
# sort하면 NlogN 흠....어떻게 되겠지!
# bisect로 해봐? 아 이거 sort하고 한 그룹만 뽑는게 아니네
# 여러 그룹을 택할 수도 있구나 -> 부분집합 아닌가?
# 백트...식으로 하면 N이 30000인데?? 다들 친구가 아니면???
# 이게 1초만에 되나??
# DP는 greedy 인가 -> 아니 근데 못하겠는데
# 19:50 예제 두개는 맞았는데.. 맨 마지막 알고리즘이 좀 쎄함
# 30000 0 1 일때 통과
# 30000 0 3000 일때 절대 안됨
# 오 내가 DP 비슷한걸 생각해냄
# 아 이거 1차원 DP 안됨. 숫자가 같을때 항상 최적 ㄴㄴ
# 24가 33 보다 작은데 합치면 더 커짐
# 순행 x 역행
# set으로 하자 => 중복 제거 아 안되네 lst -> 중복 그룹이 아니다

def union(a, b):
    repa = find(a)
    sizea = roots[repa]

    repb = find(b)
    sizeb = roots[repb]
    if repa == repb: return
    if sizea >= sizeb: # a 밑에 b가 들어간다
        roots[repa] = sizea + sizeb
        roots[repb] = -repa
        sums[repa] = sums[repa] + sums[repb]
        sums[repb] = 0 # 0이 맞나?
    else:
        roots[repb] = sizea + sizeb
        roots[repa] = -repb
        sums[repb] = sums[repa] + sums[repb]
        sums[repa] = 0 # 0이 맞나?

def find(x): # 대표자 idx를 반환
    res = roots[x]
    if res < 0: # 자식임
        real_rep = find(-res)
        roots[x] = - real_rep # 압축
        return real_rep
    else: # 대표자임
        return x # 그 idx를 반환함

N, M, K = map(int, input().split())

max_ans = 0 # 만약 모두 연결되어 있으면 못 빼앗을 수도 있음

sums = [0] + list(map(int, input().split())) # 결국 이건 sort 해야할듯?
roots = [1]*(N+1) # 0번 비워둠

for _ in range(M):
    a, b = map(int, input().split())
    union(a, b)

lst = []
for i in range(1, N+1):
    #아니면 대표자임
    msize, msum = roots[i], sums[i]
    if msize < 0 or msize >= K: continue
    lst.append((msize, msum))

DP_TABLE = [0]*K # size -> 최대 합
for size, val in lst:
    for j in range(K-1, size-1, -1):
        DP_TABLE[j] = max(DP_TABLE[j], DP_TABLE[j-size] + val)

print(max(DP_TABLE))