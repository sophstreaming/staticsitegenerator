from markdown_to_blocks import markdown_to_html_node
import os

def extract_title(markdown):

    lines = markdown.splitlines()

    for bitch in lines:

        if bitch.startswith("# "):
            return bitch.lstrip("#").strip()

    raise Exception("none of these bitches give h1 head")

def generate_page(from_path, template_path, dest_path, basepath):
    
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")

    with open(from_path) as bitch:
        markdown_contents = bitch.read()

    with open(template_path) as second_bitch:
        template_contents = second_bitch.read()

    daddy_markdown = markdown_to_html_node(markdown_contents)
    #print(daddy_markdown)
    html_daddy = daddy_markdown.to_html()

    page_title = extract_title(markdown_contents)

    titled_bitch = str.replace(template_contents, "{{ Title }}", page_title)
    complete_bitch = str.replace(titled_bitch, "{{ Content }}", html_daddy)

    complete_bitch = str.replace(complete_bitch, 'href="/', f'href="{basepath}')
    complete_bitch = str.replace(complete_bitch, 'src="/', f'src="{basepath}')
    
    directory = os.path.dirname(dest_path)
    os.makedirs(directory, exist_ok=True)
        
    with open(dest_path, "w") as fuck_you:
        fuck_you.write(complete_bitch)



def generate_pages_recursive(dir_path_content, template_path, dest_dir_path, basepath):

    all_shit = os.listdir(dir_path_content)

    for bitch in all_shit:
        bitch_path = os.path.join(dir_path_content, bitch)

        if os.path.isdir(bitch_path):
            new_destiny_path = os.path.join(dest_dir_path, bitch)
            generate_pages_recursive(bitch_path, template_path, new_destiny_path, basepath)

        else:
            if bitch_path.endswith(".md"):
                new_bitch = bitch.removesuffix(".md") + ".html"
                print(f'new bitch is {new_bitch}')
                new_dest_path_final = os.path.join(dest_dir_path, new_bitch)
                print(f"new dest path final is {new_dest_path_final}")
                generate_page(bitch_path, template_path, new_dest_path_final, basepath)

            else:
                pass