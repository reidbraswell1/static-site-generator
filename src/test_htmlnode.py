import unittest
from htmlnode import HTMLNode, LeafNode, ParentNode
from textnode import TextNode, TextType, text_node_to_html_node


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
    def test_text(self):
        node = TextNode("This is a text node", TextType.TEXT)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, None)
        self.assertEqual(html_node.value, "This is a text node")
    def test_bold(self):
        node = TextNode("Bold Text", TextType.BOLD)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "b")
        self.assertEqual(html_node.value, "Bold Text")
        self.assertEqual(html_node.to_html(), "<b>Bold Text</b>")
    def test_italic(self):
        node = TextNode("Italic Text", TextType.ITALIC)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "i")
        self.assertEqual(html_node.value, "Italic Text")
        self.assertEqual(html_node.to_html(), "<i>Italic Text</i>")
    def test_code(self):
        node = TextNode("Code Text", TextType.CODE)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "code")
        self.assertEqual(html_node.value, "Code Text")
        self.assertEqual(html_node.to_html(), "<code>Code Text</code>")
    def test_link(self):
        node = TextNode("Link Text", TextType.LINK, "www.boot.dev")
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "a")
        self.assertEqual(html_node.value, "Link Text")
        self.assertEqual(html_node.to_html(), '<a href="www.boot.dev">Link Text</a>')
    def test_image(self):
        node = TextNode("Image Alt Text", TextType.IMAGE, "https://www.boot.dev/img/bootdev-logo-full-240.webp")
        html_node = text_node_to_html_node(node)
        print(f"debug={html_node.to_html()}")
        self.assertEqual(html_node.tag, "img")
        self.assertEqual(html_node.value, "")
        print(f"debug={html_node.to_html()}")
        self.assertEqual(html_node.to_html(), '<img src="https://www.boot.dev/img/bootdev-logo-full-240.webp" alt="Image Alt Text"></img>')

if __name__ == "__main__":
    unittest.main()
