from functions.run_python_file import run_python_file

def run_tests():
    print("--- Test 1: Valid File (Usage) ---")
    print(run_python_file("calculator", "main.py"))

    print("\n--- Test 2: Valid File with Args ---")
    print(run_python_file("calculator", "main.py", ["3 + 5"]))

    print("\n--- Test 3: Running Tests ---")
    print(run_python_file("calculator", "tests.py"))

    print("\n--- Test 4: Outside Directory ---")
    print(run_python_file("calculator", "../main.py"))

    print("\n--- Test 5: Non-existent File ---")
    print(run_python_file("calculator", "nonexistent.py"))

    print("\n--- Test 6: Invalid Extension ---")
    print(run_python_file("calculator", "lorem.txt"))

if __name__ == "__main__":
    run_tests()