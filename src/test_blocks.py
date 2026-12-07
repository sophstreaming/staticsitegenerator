import unittest
from markdown_to_blocks import markdown_to_blocks, markdown_to_html_node
from blocktype import block_to_block_type, BlockType


class TestBlocks(unittest.TestCase):
    maxDiff = None
    def test_markdown_to_blocks(self):
        md = """
This is **bolded** paragraph

      This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line



- This is a list
- with items
"""
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "This is **bolded** paragraph",
                "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
                "- This is a list\n- with items",
            ],
        )

    def test_heading(self):
        markdown = "### heading"
        expected = "<div><h3>heading</h3></div>"
        test = markdown_to_html_node(markdown)

        self.assertEqual(test.to_html(), expected)

    def test_paragraphs(self):
        md = """
This is **bolded** paragraph
text in a p
tag here

This is another paragraph with _italic_ text and `code` here

"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
        "<div><p>This is <b>bolded</b> paragraph text in a p tag here</p><p>This is another paragraph with <i>italic</i> text and <code>code</code> here</p></div>",
        )


    def test_codeblock(self):
        md = """
```
This is text that _should_ remain
the **same** even with inline stuff
```
"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
        "<div><pre><code>This is text that _should_ remain\nthe **same** even with inline stuff\n</code></pre></div>",
        )    

    def test_return_block_type(self):
        block = "### lasdglsdlgLFGSG"
        result = BlockType.HEADING
        test = block_to_block_type(block)

        self.assertEqual(test, result)

        block2 = "```\nlasdglsdlgLFGSG```"
        result2 = BlockType.CODE
        test2 = block_to_block_type(block2)

        self.assertEqual(test2, result2)


if __name__ == "__main__":
    unittest.main()