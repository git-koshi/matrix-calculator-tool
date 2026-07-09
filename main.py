import numpy as np

def read_matrix(m_num):
    print(f"\n--- Matrix {m_num} Size ---")
    while True:
        try:
            row_count = int(input("Rows: "))
            col_count = int(input("Cols: "))
            if row_count > 0 and col_count > 0:
                break
            print("Size must be greater than 0.")
        except ValueError:
            print("Invalid input. Type an integer.")

    print("\nEnter rows (separate values with spaces):")
    grid = []
    
    r = 0
    while r < row_count:
        line = input(f"Row {r+1}: ").split()
        
        if len(line) != col_count:
            print(f"Expected {col_count} values, but got {len(line)}. Try again.")
            continue
            
        try:
            parsed = [float(val) for val in line]
            grid.append(parsed)
            r += 1  
        except ValueError:
            print("Numbers only, please.")

    return np.array(grid)

def main():
    print("=== MATRIX CALCULATOR ===")
    
    while True:
        try:
            total_mats = int(input("How many matrices are you working with? "))
            if total_mats > 0:
                break
            print("Enter at least 1 matrix.")
        except ValueError:
            print("Invalid number.")
            
    mats = [read_matrix(i + 1) for i in range(total_mats)]
        
    while True:
        print("\n=== MENU ===")
        if total_mats == 1:
            print("1. Transpose")
            print("2. Determinant")
            print("3. Reset / New Data")
            print("4. Exit")
        else:
            print("1. Add")
            print("2. Subtract")
            print("3. Multiply")
            print("4. Transpose")
            print("5. Determinant")
            print("6. Reset / New Data")
            print("7. Exit")
        
        limit = 4 if total_mats == 1 else 7
        user_choice = input(f"\nSelect an option (1-{limit}): ").strip()
        
        if not user_choice.isdigit() or not (1 <= int(user_choice) <= limit):
            print("Invalid choice.")
            continue
            
        op = int(user_choice)

        # Quit
        if op == limit:
            print("Goodbye!")
            break
            
        # Reset data completely
        if (total_mats == 1 and op == 3) or (total_mats > 1 and op == 6):
            while True:
                try:
                    total_mats = int(input("How many matrices are you working with? "))
                    if total_mats > 0:
                        break
                    print("Must be at least 1.")
                except ValueError:
                    print("Invalid integer.")
            mats = [read_matrix(i + 1) for i in range(total_mats)]
            continue

        # Single matrix math
        if (total_mats == 1 and op in [1, 2]) or (total_mats > 1 and op in [4, 5]):
            if total_mats == 1:
                target = mats[0]
                idx = 1
            else:
                while True:
                    try:
                        idx = int(input(f"Which matrix? (1 to {total_mats}): "))
                        if 1 <= idx <= total_mats:
                            target = mats[idx - 1]
                            break
                        print("Out of range.")
                    except ValueError:
                        print("Enter a valid integer.")
            
            if (total_mats == 1 and op == 1) or (total_mats > 1 and op == 4):
                print(f"\nTranspose of Matrix {idx}:\n", np.transpose(target))
            else:
                if target.shape[0] == target.shape[1]:
                    print(f"\nDeterminant of Matrix {idx}: {np.linalg.det(target):.2f}")
                else:
                    print(f"Error: Matrix {idx} must be a square matrix.")

        # Multi-matrix math
        else:
            print(f"Available matrices: 1 to {total_mats}")
            try:
                m1 = int(input("Select first matrix: "))
                m2 = int(input("Select second matrix: "))
                
                if not (1 <= m1 <= total_mats and 1 <= m2 <= total_mats):
                    print("Selection out of range.")
                    continue
                    
                matA = mats[m1 - 1]
                matB = mats[m2 - 1]
            except ValueError:
                print("Invalid choices.")
                continue

            if op == 1:
                if matA.shape == matB.shape:
                    print(f"\nResult (Matrix {m1} + Matrix {m2}):\n", np.add(matA, matB))
                else:
                    print("Dimension mismatch.")
                    
            elif op == 2:
                if matA.shape == matB.shape:
                    print(f"\nResult (Matrix {m1} - Matrix {m2}):\n", np.subtract(matA, matB))
                else:
                    print("Dimension mismatch.")
                    
            elif op == 3:
                if matA.shape[1] == matB.shape[0]:
                    print(f"\nResult (Matrix {m1} * Matrix {m2}):\n", np.matmul(matA, matB))
                else:
                    print("Multiplication dimension error.")

        # Single user add workflow
        if total_mats == 1:
            ask_add = input("\nAdd a second matrix to try other math operations? (y/n): ").strip().lower()
            if ask_add == 'y':
                second_mat = read_matrix(2)
                mats.append(second_mat)
                total_mats = 2
                continue
        
        loop_again = input("\nKeep using these matrices? (y/n): ").strip().lower()
        if loop_again != 'y':
            print("Goodbye!")
            break

if __name__ == "__main__":
    main()
                                                 
