import unittest
from htmlnode import HTMLNode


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

if __name__ == "__main__":
    unittest.main()
