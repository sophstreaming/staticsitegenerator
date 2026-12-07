from node_segregation import split_nodes_image, split_nodes_delimiter, split_nodes_link
from textnode import TextNode, TextType

def text_to_textnodes(text):

    old_man_node = []

    old_man_node.append(TextNode(text, TextType.TEXT))

    old_man_node = split_nodes_link(old_man_node)
    old_man_node = split_nodes_image(old_man_node)
    old_man_node = split_nodes_delimiter(old_man_node, '**', TextType.BOLD)
    old_man_node = split_nodes_delimiter(old_man_node, '_', TextType.ITALIC)
    old_man_node = split_nodes_delimiter(old_man_node, '`', TextType.CODE)

    return old_man_node