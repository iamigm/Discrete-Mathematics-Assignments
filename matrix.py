# 1. 행렬 입출력 기능
def read_matrix():
    """
    사용자로부터 행렬을 입력받아 2차원 리스트를 반환
    """
    while True:
        try:
            n = int(input("정방행렬의 크기 n 을 입력하세요.: ").strip())
            if n <= 0:
                print("오류: n 은 양의 정수여야 합니다.")
                continue
            break
        except ValueError:
            print("정수를 입력하세요.")

    mat = []
    for i in range(n):
        while True:
            row_str = input(f"행 {i+1}: ").strip()
            try:
                row = [float(x) for x in row_str.split()]
                if len(row) != n:
                    print(f"{n}개의 숫자를 입력해야 합니다. 다시 입력하세요.")
                    continue
                mat.append(row)
                break
            except ValueError:
                print("숫자만 입력하세요.")
    print()
    return mat

def print_matrix(mat, name):
    """
    행렬 출력
    """
    print(f"{name}:")
    n = len(mat)
    for i in range(n):
        for j in range(n):
            print(mat[i][j], end=" ")
        print()
    print()

def matrices_equal(A, B) -> bool:
    """
    두 행렬이 동치인지 검사하는 함수
    """
    if len(A) != len(B) or len(A[0]) != len(B[0]):
        return False
    
    n, m = len(A), len(A[0])
    for i in range(n):
        for j in range(m):
            if abs(A[i][j] - B[i][j]) > 1e-10:
                return False
    return True

# 2. 행렬식을 이용한 역행렬 계산 기능
def has_inverse(mat):
    """
    역행렬 존재 여부 반환
    """
    n = len(mat)
    if any(len(row) != n for row in mat):
        return False
    
    det = determinant(mat)
    if abs(det) < 1e-10:
        return False
    return True

def minor_matrix(mat, r, c):
    """
    소행렬 반환
    """
    return [row[:c] + row[c+1:] for i, row in enumerate(mat) if i != r]

def determinant(mat):
    """
    행렬식 반환
    """
    n = len(mat)
    if n == 0:
        return 1
    if n == 1:
        return mat[0][0]
    if n == 2:
        return mat[0][0]*mat[1][1] - mat[0][1]*mat[1][0]
    
    det = 0
    for i in range(n):
        sign = -1 if (i % 2 == 1) else 1
        det += sign * mat[0][i] * determinant(minor_matrix(mat, 0, i))
    return det

def adjugate(mat):
    """
    수반 행렬 반환
    """
    n = len(mat)
    C = [[0] * n for _ in range(n)]

    for i in range(n):
        for j in range(n):
            sign = -1 if ((i+j) % 2 == 1) else 1
            C[i][j] = sign * determinant(minor_matrix(mat, i, j))

    adj = [[C[j][i] for j in range(n)] for i in range(n)]
    return adj

def inverse_via_determinant(mat):
    """
    행렬식을 사용하여 계산된 역행렬 반환
    """
    if not has_inverse(mat):
        raise ValueError("역행렬이 존재하지 않습니다 (determinent = 0).")
    
    n = len(mat)
    det = determinant(mat)
    adj = adjugate(mat)
    inv = [[(adj[i][j] / det) for j in range(n)] for i in range(n)]
    return inv

# 3. 가우스-조던 소거법을 이용한 역행렬 계산 기능
def inverse_via_gauss_jordan(mat):
    # 정방행렬 여부 검사
    n = len(mat)
    if any(len(row) != n for row in mat):
        raise ValueError("정방행렬이 아닙니다.")
    
    # 확대행렬 구성
    M = [row[:] for row in mat] # 입력 행렬 복사
    I = [[1.0 if i == j else 0.0 for j in range(n)] for i in range(n)] # 단위 행렬 생성

    for col in range(n):
        # 열에서 절댓값이 최대인 값 (피벗) 탐색
        pivot_row = max(range(col, n), key=lambda r: abs(M[r][col]))
        pivot_val = M[pivot_row][col]
        if abs(pivot_val) < 1e-10:
            raise ValueError("역행렬이 존재하지 않습니다 (singular matrix).")
        
        # 현재 행과 피벗 행 교환
        if pivot_row != col:
            M[col], M[pivot_row] = M[pivot_row], M[col]
            I[col], I[pivot_row] = I[pivot_row], I[col]

        # 피벗을 1로 변환
        pivot = M[col][col]
        for j in range(n):
            M[col][j] /= pivot
            I[col][j] /= pivot

        # 열의 다른 원소들을 0으로 변환
        for r in range(n):
            if r == col:
                continue
            factor = M[r][col]
            if abs(factor) > 0.0:
                for j in range(n):
                    M[r][j] -= factor * M[col][j]
                    I[r][j] -= factor * I[col][j]

    return I

# 추가 기능
def verify_inverse(mat, mat_inv, tol=1e-8):
    n = len(mat)
    for i in range(n):
        for j in range(n):
            val = sum(mat[i][k] * mat_inv[k][j] for k in range(n))
            if i == j:
                if abs(val - 1) > 1e-10:
                    return False
            else:
                if abs(val) > 1e-10:
                    return False
    return True

# 4. 결과 출력 및 비교 기능
def main():
    A = read_matrix()
    print_matrix(A, "입력 행렬 A")

    # 행렬식을 이용한 역행렬 계산
    try:
        inv_det = inverse_via_determinant(A)
        print_matrix(inv_det, "행렬식을 이용한 A의 역행렬")
    except ValueError as e:
        print(f"[행렬식] 역행렬 계산 불가: {e}")
        inv_det = None

    # 가우스-조던 소거법을 이용한 역행렬 계산
    try:
        inv_gj = inverse_via_gauss_jordan(A)
        print_matrix(inv_gj, "가우스-조던 소거법을 이용한 A의 역행렬")
    except ValueError as e:
        print(f"[가우스-조던] 역행렬 게산 불가: {e}")
        inv_gj = None

    # 결과 비교
    if inv_det is not None and inv_gj is not None:
        same = matrices_equal(inv_det, inv_gj)
        if same:
            print("두 방법의 결과가 동일합니다.")
        else:
            print("두 방법의 결과가 동일하지 않습니다.")
    elif inv_det is None and inv_gj is None:
        print("역행렬이 존재하지 않습니다.")
    else:
        print("수치 불안정으로 인해 한 방법만 성공했습니다.")
    print()

    # 추가 기능
    if inv_det is not None:
        if verify_inverse(A, inv_gj):
            print("[행렬식] 입력 행렬과 역행렬의 곱이 항등행렬입니다.")
        else:
            print("[행렬식] 역행렬 검증 실패")
    if inv_gj is not None:
        if verify_inverse(A, inv_gj):
            print("[가우스-조던] 입력 행렬과 역행렬의 곱이 항등행렬입니다.")
        else:
            print("[가우스-조던] 역행렬 검증 실패")

if __name__ == "__main__":
    main()