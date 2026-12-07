from enum import Enum

class BlockType(Enum):
    PARAGRAPH = "just normal"
    HEADING = "1 - 6 # then a space then text"
    CODE = " 3 ` then newline and end with 3 `"
    QUOTE = "> on every line maybe with space"
    UNORDERED_LIST = "must start with - and space on each line"
    ORDERED_LIST = "number plus dot must start with 1 must increment"

def block_to_block_type(block):

    lines = block.splitlines()
    
    if block.startswith("#") and not block.startswith("#######"):
        return BlockType.HEADING

    elif block.startswith("```\n") and block.endswith("```"):
        return BlockType.CODE

    elif all(line.startswith(">") for line in lines):
        return BlockType.QUOTE

    elif all(line.startswith("- ") for line in lines):
        return BlockType.UNORDERED_LIST

    elif block.startswith("1.") and all(line.split(".")[0].isdecimal() for line in lines):
        return BlockType.ORDERED_LIST

    else:
        return BlockType.PARAGRAPH