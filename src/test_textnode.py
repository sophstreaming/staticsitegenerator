import unittest
from textnode import TextNode, TextType, text_node_to_html_node


class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)
        node3 = TextNode("bitch", TextType.IMAGE)
        node4 = TextNode("this is very boring", TextType.TEXT)
        node5 = TextNode("this one is keesh actually", TextType.ITALIC, "twitch.tv/keesh___")
        node6 = TextNode("i ran out of beer", TextType.LINK)
        self.assertEqual(node, node2)
        self.assertNotEqual(node6, node5)
        self.assertNotEqual(node4, node3)
        self.assertNotEqual(node5, node3)

    def test_text(self):
        node = TextNode("This is a text node", TextType.TEXT)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, None)
        self.assertEqual(html_node.value, "This is a text node")


if __name__ == "__main__":
    unittest.main()