from functions.get_file_content import get_file_content

def run_tests():
    print("Reading from dir calculator file main.py:")
    print(get_file_content("calculator", "main.py"))

    # Test 2: Subdirectory (pkg)
    print("Reading from dir calculator file pkg/calculator.py")
    print(get_file_content("calculator", "pkg/calculator.py"))

    # Test 3: System directory (/bin) - Security Check
    print("Reading from dir calculator file /bin/cat")
    print(get_file_content("calculator", "/bin/cat"))

    # Test 4: Path traversal (../) - Security Check
    print("Reading from dir calculator file pkg/does_not_exist.py")
    print(get_file_content("calculator", "pkg/does_not_exist.py"))

if __name__ == "__main__":
    run_tests()