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
