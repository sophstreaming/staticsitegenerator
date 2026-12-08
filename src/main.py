import sys
from move_bitch import move_bitch
from generate_page import generate_pages_recursive

def main():
    bitch = "some bullshit"

    if len(sys.argv) > 1 and sys.argv[1]:
        basepath = sys.argv[1]
    else:
        basepath = "/"

    move_bitch("./static", "./docs")
    generate_pages_recursive("./content", "./template.html", "./docs", basepath)

    print(bitch)

main()