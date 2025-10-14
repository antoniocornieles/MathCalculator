# Python Math & Linear Algebra Calculator

## Description
This project is a Python-based toolkit for arithmetic, linear algebra, and statistics.  
It began as a personal exploration inspired by the SageMath computer algebra system and has evolved into a multifunctional calculator library with modular design.  

The calculator includes working features for:
- Basic arithmetic operations (add, subtract, multiply, divide, exponentiation)
- Linear algebra analysis (RREF, identity matrix checks, pivot detection, consistency, dependent/free variables, singularity detection)
- Statistical calculations (mean, mode)
- Parsing of simple linear equations for matrix analysis

The project is ongoing — I plan to expand it further to include more advanced math, statistics, and eventually physics-related computations. An interactive interface is also in development.

---

## Features

### Arithmetic
- `add(a, b)` – returns the sum
- `subtract(a, b)` – returns the difference
- `multiply(a, b)` – returns the product
- `divide(a, b)` – returns the quotient (with zero-division handling)
- `exponentiate(a, b)` – returns a raised to the power of b (with error handling)

### Linear Algebra
- `rref(matrix)` – computes the Reduced Row Echelon Form
- `is_identity(matrix)` – checks if a matrix is an identity matrix
- `isPivotCol(matrix, colNum)` – detects pivot columns
- `isSquare(matrix)` – checks if a matrix is square
- `get_r(matrix)` – counts pivot columns (matrix rank)
- `getDependentVars(matrix)` – lists dependent variables
- `getFreeVars(matrix)` – lists free variables
- `isConsistent(matrix)` – checks if an augmented system is consistent
- `numSols(matrix)` – prints number of solutions
- `isSingular(matrix)` – checks if a matrix is singular

### Statistics
- `mean(list)` – computes average
- `mode(list)` – computes mode

### Equation Parsing
- `parse_equations()` – converts a simple comma-separated system of equations into a NumPy matrix

---

## Example Usage
```python
from calculator import add, divide, rref, is_identity, mean, mode
import numpy as np

# Arithmetic
print(add(10, 5))       # 15
print(divide(10, 2))    # 5.0

# Linear Algebra
matrix = np.array([[1, 2], [3, 4]])
rref_matrix = rref(matrix)
print(rref_matrix)
print(is_identity(rref_matrix))  # False

# Statistics
print(mean([1, 2, 3]))   # 2.0
mode([1, 2, 2, 3])       # 2


