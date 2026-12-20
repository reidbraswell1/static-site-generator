import unittest
from htmlnode import HTMLNode, LeafNode, ParentNode


class TestHTMLNode(unittest.TestCase):
    def test_props_to_html(self):
        html_node = HTMLNode("<a>","Boot.dev",None,{"href": "https://www.boot.dev", "target": "_blank"})
        print(f"Props={html_node.props_to_html()}")
        self.assertEqual(html_node.props_to_html(),f'href="https://www.boot.dev" target="_blank"', msg="Fail should be equal")

        html_node = HTMLNode("<a>","Boot.dev",None,None)
        print(f"Props={html_node.props_to_html()}")
        self.assertEqual(html_node.props_to_html(),"", msg="Fail should be equal")
        html_node = HTMLNode("<span>",None,None,{"style":"color:#24292E;--shiki-dark:#FFD700"})
        print(f"Props={html_node.props_to_html()}")
        self.assertEqual(html_node.props_to_html(),f'style="color:#24292E;--shiki-dark:#FFD700"', msg="Fail should be equal")

    def test_values(self):
        node = HTMLNode(
            "div",
            "I wish I could read",
        )
        self.assertEqual(
            node.tag,
            "div",
        )
        self.assertEqual(
            node.value,
            "I wish I could read",
        )
        self.assertEqual(
            node.children,
            None,
        )
        self.assertEqual(
            node.props,
            None,
        )

    def test_repr(self):
        node = HTMLNode(
            "p",
            "What a strange world",
            None,
            {"class": "primary"},
        )
        print(f"node.__repr__()={node.__repr__()}")
        self.assertEqual(
            node.__repr__(),
            "HTMLNode(tag='p', value='What a strange world', children=None, props={'class': 'primary'})",
        )

class TestHTMLNode(unittest.TestCase):
    def test_leaf_repr(self):
        node = LeafNode(
            "p",
            "What a strange world",
            {"class": "primary"},
        )
        print(f"node.__repr__()={node.__repr__()}")
        self.assertEqual(
            node.__repr__(),
            "LeafNode(tag='p', value='What a strange world', props={'class': 'primary'})",
        )
    def test_leaf_to_html(self):
        node = LeafNode(
            "p",
            "What a strange world",
            {"class": "primary"},
        )
        self.assertEqual(
            node.to_html(),
            '<p class="primary">What a strange world</p>',
        )
        node = LeafNode(
            "a",
            "Click me!",
            {"href": "https://www.google.com"},
        )
        self.assertEqual(
            node.to_html(),
            '<a href="https://www.google.com">Click me!</a>',
        )
    def test_leaf_to_html_no_tag(self):
        node = LeafNode(None, "Hello, world!")
        self.assertEqual(node.to_html(), "Hello, world!")
    def test_to_html_with_childrren1(self):
        node = ParentNode("p", [LeafNode("b", "Bold text"), LeafNode(None, "Normal text"), LeafNode("i", "italic text"), LeafNode(None, "Normal text"), ],)
        self.assertEqual(node.to_html(), "<p><b>Bold text</b>Normal text<i>italic text</i>Normal text</p>")
    def test_to_html_with_children2(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")


if __name__ == "__main__":
    unittest.main()
