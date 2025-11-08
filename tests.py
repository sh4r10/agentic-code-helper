from functions.get_files_info import get_files_info
from functions.get_file_content import get_file_content
from functions.write_file import write_file
from functions.run_python_file import run_python_file


def main():
    # res_curr = get_files_info("calculator", ".")
    # print('Results for current directory:')
    # print(res_curr)
    # print("")
    #
    # res_pkg = get_files_info("calculator", "pkg")
    # print("Results for 'pkg' directory:")
    # print(res_pkg)
    # print("")
    #
    # res_bin = get_files_info("calculator", "/bin")
    # print("Results for '/bin' directory:")
    # print(res_bin)
    # print("")
    #
    # res_rel = get_files_info("calculator", "../")
    # print("Results for '../' directory:")
    # print(res_rel)
    # print("")

    # res = get_file_content("calculator", "lorem.txt")
    # print(res)
    # print(get_file_content("calculator", "main.py"))
    # print(get_file_content("calculator", "pkg/calculator.py"))
    # print(get_file_content("calculator", "/bin/cat"))
    # print(get_file_content("calculator", "pkg/does_not_exist.py"))

    # print(write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum"))
    # print(write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"))
    # print(write_file("calculator", "/tmp/temp.txt", "this should not be allowed"))

    print(run_python_file("calculator", "main.py"))
    print(run_python_file("calculator", "main.py", ["3 + 5"]))
    print(run_python_file("calculator", "tests.py"))
    print(run_python_file("calculator", "../main.py"))
    print(run_python_file("calculator", "nonexistent.py"))
    print(run_python_file("calculator", "lorem.txt"))


if __name__ == "__main__":
    main()
