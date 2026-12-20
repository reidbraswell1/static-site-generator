class HTMLNode:
    def __init__(self,
                 tag: str|None=None, 
                 value: str|None=None, 
                 children: list["HTMLNode"]|None=None, 
                 props: dict[str, str]|None=None):
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props
    def to_html(self):
        raise NotImplementedError("to_html method not implemented")
    def props_to_html(self) -> str:
        if self.props:
           return " ".join(f'{key}="{value}"' for key, value in self.props.items())
        return ""
    def __str__(self) -> str:
        return self.to_html()
    def __repr__(self) -> str:
        return (
            f"HTMLNode(tag={self.tag!r}, value={self.value!r}, "
            f"children={self.children!r}, props={self.props!r})"
        )

class LeafNode(HTMLNode):
    def __init__(self,
                 tag: str|None,
                 value: str,
                 props: dict[str, str]|None=None):
        super().__init__(tag, value, None, props)
        self.tag = tag
        self.value = value
        self.props = props
    def to_html(self) -> str:
        if self.value is None:
           raise ValueError("invalid HTML: no value")
        if self.tag is None:
           return self.value
        else:
           if self.props is None:
              return f"<{self.tag}>{self.value}</{self.tag}>"
           else:
              return f"<{self.tag} {self.props_to_html()}>{self.value}</{self.tag}>"
    def props_to_html(self) -> str:
        if self.props:
           return " ".join(f'{key}="{value}"' for key, value in self.props.items())
        return ""
    def __str__(self) -> str:
        return self.to_html()
    def __repr__(self) -> str:
        return (
            f"LeafNode(tag={self.tag!r}, value={self.value!r}, "
            f"props={self.props!r})"
        )


class ParentNode(HTMLNode):
    def __init__(self,
                 tag: str|None,
                 children: list["HTMLNode"]|None ,
                 props: dict[str, str]|None=None):
        super().__init__(tag, None, children, props)
        self.tag = tag
        self.children = children
        self.props = props
    def to_html(self) -> str:
        if self.tag is None or self.tag == "":
           raise ValueError("Invalid HTML: no tag")
        if self.children is None or len(self.children) == 0:
           raise ValueError("invalid HTML: no children")
        children_html = "".join(child.to_html() for child in self.children)
        return f"<{self.tag}{self.props_to_html()}>{children_html}</{self.tag}>"
    def __repr__(self) -> str:
        return f"ParentNode(tag={self.tag!r}, children={self.children!r}, props={self.props!r})"
