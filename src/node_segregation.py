from textnode import TextNode, TextType
from all_american_regex import extract_markdown_links, extract_markdown_images

def split_nodes_delimiter(old_nodes: list[TextNode], delimiter: str, text_type: TextType) -> list[TextNode]:
    new_nodes = []

    for node in old_nodes:
        if node.text_type is not TextType.TEXT:
            new_nodes.append(node)
            continue

        if delimiter not in node.text:
            new_nodes.append(node)
            continue
        
        little_list = []

        split = node.text.split(delimiter)

        if len(split) % 2 == 0:
            raise Exception("invalid markdown u ugly fuck")

        fuck = True

        for bitch in split:
            if not bitch:
                pass
            
            elif fuck:
                little_list.append(TextNode(bitch, TextType.TEXT))

            else:
                little_list.append(TextNode(bitch, text_type))

            fuck = not fuck

        new_nodes.extend(little_list)

    return new_nodes

def split_nodes_image(old_nodes: list[TextNode]) -> list[TextNode]:
    new_nodes = []

    for node in old_nodes:
        if node.text_type is not TextType.TEXT:
            new_nodes.append(node)
            continue
        
        images = extract_markdown_images(node.text)

        if not images and node.text:
            new_nodes.append(node)
            continue
        
        little_list = []

        og_text = node.text

        for alt_bitch, image_bitch in images:

            split = og_text.split(f"![{alt_bitch}]({image_bitch})", 1)

            if split[0]:
                little_list.append(TextNode(split[0], TextType.TEXT))

            little_list.append(TextNode(alt_bitch, TextType.IMAGE, image_bitch))

            og_text = split[1]

        if og_text:
            little_list.append(TextNode(og_text, TextType.TEXT))

        new_nodes.extend(little_list)

    return new_nodes

def split_nodes_link(old_nodes: list[TextNode]) -> list[TextNode]:
    new_nodes = []

    for node in old_nodes:
        if node.text_type is not TextType.TEXT:
            new_nodes.append(node)
            continue
        
        links = extract_markdown_links(node.text)

        if not links and node.text:
            new_nodes.append(node)
            continue
        
        little_list = []

        og_text = node.text

        for alt_bitch, link_bitch in links:

            split = og_text.split(f"[{alt_bitch}]({link_bitch})", 1)

            if split[0]:
                little_list.append(TextNode(split[0], TextType.TEXT))

            little_list.append(TextNode(alt_bitch, TextType.LINK, link_bitch))

            og_text = split[1]

        if og_text:
            little_list.append(TextNode(og_text, TextType.TEXT))

        new_nodes.extend(little_list)

    return new_nodes