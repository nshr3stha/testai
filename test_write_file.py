from functions.write_file import write_file

def run_tests():
    print("Writing to dir calculator file lorem.txt:")
    print(write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum"))

    # Test 2: Subdirectory (pkg)
    print("Writing to dir calculator file pkg/morelorem.txt")
    print(write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"))

    # Test 3: System directory (/bin) - Security Check
    print("Reading to dir calculator file /tmp/temp.txt")
    print(write_file("calculator", "/tmp/temp.txt", "this should not be allowed"))

if __name__ == "__main__":
    run_tests()