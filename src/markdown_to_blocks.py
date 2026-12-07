from htmlnode import ParentNode, LeafNode
from blocktype import block_to_block_type, BlockType
from text_to_ass import text_to_textnodes
from textnode import text_node_to_html_node

def markdown_to_blocks(markdown):
    
    bitch_blocks = markdown.split("\n\n")

    strippers = []
    
    for bitch in bitch_blocks:
        nakey = bitch.strip()

        if nakey:
            strippers.append(nakey)

    return strippers

def text_to_children(text):
    text_nodes = text_to_textnodes(text)
    babies = []

    for bitch in text_nodes:
        baby = text_node_to_html_node(bitch)
        babies.append(baby)

    return babies

def markdown_to_html_node(markdown):

    blocks = markdown_to_blocks(markdown)

    list_of_children = []

    for bitch in blocks:

        bitch_type = block_to_block_type(bitch)

        match bitch_type:

            case BlockType.QUOTE:

                lines = bitch.splitlines(keepends=True)
                value = ""
                
                for line in lines:
                    value += line.removeprefix(">").lstrip()

                grandchildren = text_to_children(value)

                a_child = ParentNode('blockquote', grandchildren)
                list_of_children.append(a_child)

            case BlockType.UNORDERED_LIST:

                lines = bitch.splitlines()
                grandchildren = []

                for line in lines:
                    value = line.removeprefix("- ").strip()
                    grandbabies = text_to_children(value)
                    a_grandchild = ParentNode('li', grandbabies)
                    grandchildren.append(a_grandchild)

                a_child = ParentNode('ul', grandchildren)
                list_of_children.append(a_child)

            case BlockType.ORDERED_LIST:

                lines = bitch.splitlines()
                grandchildren = []

                for line in lines:
                    split_line = line.split(".", 1)
                    value = split_line[1].strip()
                    grandbabies = text_to_children(value)
                    a_grandchild = ParentNode('li', grandbabies)
                    grandchildren.append(a_grandchild)

                a_child = ParentNode('ol', grandchildren)
                list_of_children.append(a_child)

            case BlockType.CODE:

                value_with_newline = bitch.strip("`")
                value = value_with_newline.lstrip("\n")
                grandchildren = []

                a_grandchild = LeafNode('code', value)
                grandchildren.append(a_grandchild)

                a_child = ParentNode('pre', grandchildren)
                list_of_children.append(a_child)

            case BlockType.HEADING:
                counter = 0

                for char in bitch:
                    if char == "#":
                        counter += 1

                    else:
                        break

                tag = f"h{counter}"

                value = bitch.lstrip("#").lstrip(" ")
                grandchildren = text_to_children(value)

                a_child = ParentNode(tag, grandchildren)
                list_of_children.append(a_child)

            case BlockType.PARAGRAPH:

                value = bitch.replace("\n", " ")
                grandchildren = text_to_children(value)

                a_child = ParentNode('p', grandchildren)
                list_of_children.append(a_child)

    big_daddy = ParentNode('div', list_of_children)
    return big_daddy
