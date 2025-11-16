#1 관계 행렬 입력 기능
def read_matrix():
    """
    사용자로부터 5 x 5 크기의 정방행렬을 입력받아 2차원 리스트를 반환
    """
    print("5 x 5 크기의 정방행렬을 행 단위로 입력하세요.")

    mat = []
    for i in range(5):
        while True:
            row_str = input(f"행 {i+1}: ").strip()
            try:
                row = [int(x) for x in row_str.split()]
                if len(row) != 5:
                    print("5개의 숫자를 입력해야 합니다. 다시 입력하세요.")
                    continue
                if not all(x in [0,1] for x in row):
                    print("0 또는 1만 입력해야 합니다.")
                    continue
                mat.append(row)
                break
            except ValueError:
                print("숫자만 입력하세요.")
    print()
    return mat


#2 동치 관계 판별 기능
def is_reflexive(mat):
    """
    반사 관계를 만족할 때 참을 반환
    """
    for i in range(5):
        if mat[i][i] != 1:
            return False
    return True

def is_symmetric(mat):
    """
    대칭 관계를 만족할 때 참을 반환
    """
    for i in range(5):
        for j in range(5):
            if mat[i][j] != mat[j][i]:
                return False
    return True

def is_transitive(mat):
    """
    추이 관계를 만족할 때 참을 반환
    """
    for i in range(5):
        for j in range(5):
            if mat[i][j] == 1:
                for k in range(5):
                    if mat[j][k] == 1 and mat[i][k] == 0:
                        return False
    return True

def check_equivalence(mat):
    """
    반사/대칭/추이 관계를 모두 만족할 때 참을 반환
    """
    r = is_reflexive(mat)
    s = is_symmetric(mat)
    t = is_transitive(mat)
    print(f"반사성: {r}, 대칭성: {s}, 추이성: {t}")
    return r and s and t


#3 동치 관계일 경우 동치류 출력 기능
def equivalence_classes(mat):
    """
    - 각 원소별 동치류 출력
    - 중복을 제거한 동치류 집합 출력 및 반환
    """
    A = [1,2,3,4,5]
    n = 5

    classes = []
    for i in range(n):
        eq_class = [A[j] for j in range(n) if mat[i][j] == 1]
        classes.append(eq_class)

    # 원소별 동치류 출력
    print("\n각 원소별 동치류:")
    for i, a in enumerate(A):
        cls = classes[i]
        cls_str = ", ".join(str(x) for x in cls)
        print(f"[{a}] = {{{cls_str}}}")

    # 중복 제거 후 동치류 집합 구성
    visited = set()
    partition = []
    for cls in classes:
        key = tuple(sorted(cls))
        if key not in visited:
            visited.add(key)
            partition.append(sorted(cls))

    print("\n동치류 집합:")
    part_str_list = ["{" + ", ".join(str(x) for x in cls) + "}" for cls in partition]
    print("{" + ", ".join(part_str_list) + "}")

    return partition


#4 폐포 구현 기능
def reflexive_closure(mat):
    new = [row[:] for row in mat]
    for i in range(5):
        new[i][i] = 1
    return new

def symmetric_closure(mat):
    new = [row[:] for row in mat]
    for i in range(5):
        for j in range(5):
            if mat[i][j] == 1:
                new[j][i] = 1
    return new

def transitive_closure(mat):
    new = [row[:] for row in mat]
    for k in range(5):
        for i in range(5):
            for j in range(5):
                if new[i][k] == 1 and new[k][j] == 1:
                    new[i][j] = 1
    return new

def apply_closures(mat):
    print("\n==================================== 반사 폐포 전/후 ====================================")
    print("전:", mat)
    mat_r = reflexive_closure(mat)
    print("후:", mat_r)

    print("\n==================================== 대칭 폐포 전/후 ====================================")
    print("전:", mat_r)
    mat_s = symmetric_closure(mat_r)
    print("후:", mat_s)

    print("\n==================================== 추이 폐포 전/후 ====================================")
    print("전:", mat_s)
    mat_t = transitive_closure(mat_s)
    print("후:", mat_t)

    print("\n폐포 적용 후 동치 관계 판별:")
    if check_equivalence(mat_t):
        equivalence_classes(mat_t)
    else:
        print("폐포 후에도 동치 관계가 아님")

    return mat_t


# 추가 기능: 관계의 합성
def compose(R, S):
    """
    두 관계 R, S의 합성 S ∘ R 을 반환 (불 대수식 행렬 곱)
    """
    n = len(R)
    C = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            val = 0
            for k in range(n):
                if R[i][k] == 1 and S[k][j] == 1:
                    val = 1
                    break
            C[i][j] = val
    return C


# 실행
def main():
    mat = read_matrix()

    print("입력된 관계 행렬:")
    for row in mat:
        print(row)

    print("\n동치 관계 판별 결과:")
    if check_equivalence(mat):
        print("\n이 관계는 동치 관계입니다.")
        equivalence_classes(mat)
    else:
        print("\n이 관계는 동치 관계가 아닙니다.")
        print("폐포를 적용하여 동치 관계로 변환합니다.")
        apply_closures(mat)

    print("\n==================================== R^2 분석 ====================================")
    R2 = compose(mat, mat)

    print("R^2 관계 행렬:")
    for row in R2:
        print(row)

    print("\nR^2의 반사/대칭/추이 여부:")
    check_equivalence(R2)

    print("\nR^2에서 새로 생긴 (i,j) 쌍:")
    added = []
    for i in range(5):
        for j in range(5):
            if R2[i][j] == 1 and mat[i][j] == 0:
                added.append((i + 1, j + 1))

    if added:
        print(added)
    else:
        print("새로 추가된 쌍이 없습니다. (R^2 ⊆ R)")

if __name__ == "__main__":
    main()