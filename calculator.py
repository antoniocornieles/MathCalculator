import numpy as np
import re

'''eventually take print statements out and import
    this to another file and use these functions or might be helpful to print
    matricies rref them and then print other info
    matrix defined m x n'''

def rref(matrix):
    """
    Compute the Reduced Row Echelon Form (RREF) of a given matrix using NumPy.
    :param matrix: A 2D list or NumPy array.
    :return: The RREF of the matrix as a NumPy array.
    """
    A = np.array(matrix, dtype=float)  # Convert to float for division
    rows, cols = A.shape
    pivot_row = 0

    for pivot_col in range(cols):
        # Step 1: Find the pivot element
        max_row = np.argmax(abs(A[pivot_row:, pivot_col])) + pivot_row
        if abs(A[max_row, pivot_col]) < 1e-10:  # Skip column if pivot is nearly zero
            continue

        # Step 2: Swap rows to move the pivot to the current row
        A[[pivot_row, max_row]] = A[[max_row, pivot_row]]

        # Step 3: Normalize the pivot row
        A[pivot_row] /= A[pivot_row, pivot_col]

        # Step 4: Eliminate entries in the pivot column for all other rows
        for r in range(rows):
            if r != pivot_row:
                A[r] -= A[r, pivot_col] * A[pivot_row]

        # Move to the next row
        pivot_row += 1
        if pivot_row == rows:
            break

    return np.round(A, decimals=10)  # Round to avoid floating-point errors


# Example usage for calculator matricies can/will be fixed sized on computation...
matrix1 = np.array([[1, 2, 1],
          [2, 4, 0],
          [3, 6, 9]])

matrix2 = np.array([[1, 2, 3],
                    [4, 5, 6],
                    [7, 8, 9]])

matrix3 = np.array([[1,0,0],
                    [0,1,0],
                    [0,0,1]])

rref_matrix = rref(matrix2)
print("Calculator Interface is a work in progress as I implement more features")
print("RREF:")
print(rref_matrix)

'''matrix = np.array([[1,2,1],[2,4,0],[3,6,9]])

print(matrix)
rref_matrix = rref(matrix)
print(rref_matrix)'''

def is_identity(matrix):
    """
    Check if a given matrix is an identity matrix.
    :param matrix: A square NumPy array.
    :return: True if the matrix is an identity matrix, otherwise False.
    """
    dimensions = int(matrix.shape[0])
    # Create an identity matrix of the same shape
    identity = np.eye(dimensions)
    #print(identity)

    # Check if the matrix is equal to the identity matrix
    return np.array_equal(matrix, identity)
# Example Usage

matrix4 = np.array([[-7, -6, -12, -33],
                    [5, 5, 7, 24],
                    [1, 0, 4, 5]])

print("Testing is_identity function to check if input matrix is an identity matrix or not")
print(is_identity(matrix1))  # Output: False
print(is_identity(matrix2))  # Output: False
print(is_identity(matrix3)) #should be true

'''from here we may be able to tell
nonsingular vs singular
inconsietent vs consistent
number of solutions
homogeneous or nonhomogeneous
square matrix or not ... isSquare(matrixIn)
identity matrix or not ... is_identity(matirxIn)
get r or number of pivot columns
'''

'how to detect a pivot column' '...isPivotCol(matrixIn, colNum)'
'iterate through column if elem is not 1 or 0 we know it is not pivot'

#kind of another way to do an identity matrix 4x4 this time
a = np.diag([1,1,1,1])
D = []
F = []

def isPivotCol(matrix, colNum):
    for i in range(matrix.shape[0]):
        if(matrix[i][colNum] != 0 and matrix[i][colNum] != 1):
            return False

    return True

def isSquare(matrix):
    if (matrix.shape[0] == matrix.shape[1]):
        return True

    return False

def get_r(matrix):
    count = 0
    for i in range(matrix.shape[1]):
        if(isPivotCol(matrix, i)):
            count += 1

    return count


'''def get_r(matrix):
    return np.linalg.matrix_rank(matrix)''' 'function given by chatGPT'


def getDependentVars(matrix):
    for i in range(matrix.shape[1]):
        if(isPivotCol(matrix, i)):
            D.append(i+1)

def getFreeVars(matrix):
    for i in range(matrix.shape[1]):
        if(not isPivotCol(matrix, i)):
            F.append(i+1)

'''assuming an augmented matrix is entered'''
def get_n(matrix):
    return matrix.shape[1] - 1

def isConsistent(matrix):
    return not isPivotCol(matrix, matrix.shape[1]-1)

def numSols(matrix):
    if (not isConsistent(matrix)):
        print("NO SOLUTIONS\n")

    elif(get_r(matrix) == get_n(matrix)):
        print("1 UNIQUE SOLUTION\n")
        for i in range(matrix.shape[0]):
            print(matrix[i][matrix.shape[1]-1])

    elif(get_r(matrix) < get_n(matrix)):
         print("INFINITE SOLUTIONS\n")

def isSingular(matrix):
    if (not is_identity(rref(matrix))):
        return True

    else:
        return False


'''BASIC OPERATIONS'''

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero.")
    return a / b

def exponentiate(a, b):
    try:
        return a ** b
    except (TypeError, OverflowError, ValueError) as e:
        raise ValueError(f"Invalid exponentiation: {e}")

print("Testing basic operations")

if __name__ == "__main__":
    x = 10
    y = 5

    try:
        print(f"{x} + {y} = {add(x, y)}")
        print(f"{x} - {y} = {subtract(x, y)}")
        print(f"{x} * {y} = {multiply(x, y)}")
        print(f"{x} / {y} = {divide(x, y)}")
        print(f"{x} ** {y} = {exponentiate(x, y)}")
    except ValueError as err:
        print(f"Error: {err}")

'''END OF BASIC OPERATIONS'''

'''statistics pack'''
def mean(list):
    avg = 0
    for element in list:
        avg += element

    return(avg/len(list))

def mode(items):
    counts = {}
    for item in items:
        counts[item] = counts.get(item,0) + 1

    mF = max(counts, key=counts.get)
    print(mF)

def parse_equations():
    print("Input equations like this: 2x1+3x2-4x3, 1x1-5x2+2x3")
    stringIn = input().strip()
    equations = [eq.strip() for eq in stringIn.split(",")]

    coeff_matrix = []
    for eq in equations:
        # Finds terms like +2x1, -4x3, x2 (implied 1), -x1 (implied -1)
        terms = re.findall(r'([+-]?\d*)x(\d+)', eq.replace(" ", ""))
        # terms → list of (coefficient, variable_index)

        row = {}
        for coeff, var in terms:
            if coeff in ["", "+"]:   # handle implicit +1
                coeff = 1
            elif coeff == "-":      # handle implicit -1
                coeff = -1
            else:
                coeff = int(coeff)

            var_index = int(var) - 1  # x1 → col 0
            row[var_index] = coeff

        # Fill missing variables with 0
        max_index = max(row.keys())
        row_list = [row.get(i, 0) for i in range(max_index+1)]
        coeff_matrix.append(row_list)

    return np.array(coeff_matrix, dtype=int)


print("Yet to implement more test cases, coming soon...")

'''end statistics pack'''

'''EIGENVALUES AND VECTORS'''

'''def func1():
    print("Input Equations like this: nc1x1+nc2x2+nc3x3....ncxn where n is coefficient, specifiy even if it is 1 and seperate equations with a comma")
    stringIn = input()
    sepEqs = []
    stringIn.strip()
    sepEqs = stringIn.split(",")
    print(sepEqs)

    'for equation in sepEqs:
        if(re.findall(r"\d+(?=x)", equation)):
            print("hi")

    stuff =[]

    for equation in sepEqs:
        stuff.append(re.findall(r"\d+(?=x)", equation))

    print(stuff)'''







'''det(A-lambda*I) resulting output is a solvable (hopefully) polynomial'''

'''import re
import numpy as np'''

'''END'''



'''print(is_identity(a))
print(isSquare(rref_matrix))
print(get_r(a))
print(isConsistent(a))
print(get_n(a))
x = rref(matrix2)
print(x)
numSols(x)
getDependentVars(x)
getFreeVars(x)
print("Dependent Vars:", D)
print("Free Vars:", F)

matrix3 = [[1, -1, 2],
            [2, 1, 1],
            [1, 1, 0]]

print(isSingular(matrix3))
a = np.multiply(matrix3,2.0)
print(a)
print(matrix3+matrix1)

print(add(2,6))
print(subtract(9,3))
print(multiply(6,4))
print(divide(15,3))

hi = [10, 7, 72]
print("avg is: ",mean(hi))
mode([3,6,9,0,8,4,9,2,7,4,9,1,7,9,9,1,5,4])'''
