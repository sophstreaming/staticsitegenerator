from textnode import TextNode
from textnode import TextType
from move_bitch import move_bitch
from generate_page import generate_page, generate_pages_recursive

def main():
    bitch = "some bullshit"
    move_bitch("./static", "./public")
    generate_pages_recursive("./content", "./template.html", "./public")
    print(bitch)

main()