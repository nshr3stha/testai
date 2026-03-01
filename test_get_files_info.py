from functions.get_files_info import get_files_info

def run_tests():
    # Test 1: Current directory (.)
    print("Result for current directory:")
    print(get_files_info("calculator", "."))

    # Test 2: Subdirectory (pkg)
    print("Result for 'pkg' directory:")
    print(get_files_info("calculator", "pkg"))

    # Test 3: System directory (/bin) - Security Check
    print("Result for '/bin' directory:")
    print(get_files_info("calculator", "/bin"))

    # Test 4: Path traversal (../) - Security Check
    print("Result for '../' directory:")
    print(get_files_info("calculator", "../"))

if __name__ == "__main__":
    run_tests()