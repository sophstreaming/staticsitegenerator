import unittest
from htmlnode import HTMLNode, LeafNode, ParentNode

class TestHTMLNode(unittest.TestCase):
    def test_eq(self):
        node = HTMLNode()
        node2 = HTMLNode(value="dsjhdskfhalkfh")
        node3 = HTMLNode(tag="h1")
        node4 = HTMLNode(tag="h1")
        node5 = HTMLNode()
        node6 = HTMLNode(props={"fuck": "you", "bitch": "also bitch"})
        self.assertNotEqual(node, node2)
        self.assertEqual(node5.props_to_html(), "")
        self.assertEqual(node6.props_to_html(), ' fuck="you" bitch="also bitch"')
        self.assertNotEqual(node5, node3)

    def test_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, world!")
        node2 = LeafNode("h", "bitch")
        node3 = LeafNode("p", "Hello, world!", props={"fuck": "you", "bitch": "also bitch"})
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")
        self.assertEqual(node3.to_html(), '<p fuck="you" bitch="also bitch">Hello, world!</p>',)
        self.assertNotEqual(node2.to_html(), "<a>>bitch</a>")

    def test_to_html_with_children(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")


    def test_to_html_with_grandchildren(self):
        grandchild_node = LeafNode("b", "grandchild")
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(
            parent_node.to_html(),
            "<div><span><b>grandchild</b></span></div>",
        )

    def test_of_parent_node_with_props(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("p", [child_node], props={"fuck": "you", "bitch": "also bitch"})
        self.assertEqual(parent_node.to_html(), '<p fuck="you" bitch="also bitch"><span>child</span></p>')


if __name__ == "__main__":
    unittest.main()