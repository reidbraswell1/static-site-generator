from textnode import TextNode, TextType

def split_nodes_delimiter(
    old_nodes: list[TextNode],
    delimiter: str,
    text_type: TextType,
) -> list[TextNode]:
    if not delimiter:
        raise ValueError("Delimiter cannot be empty")

    new_nodes = []

    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue

        parts = node.text.split(delimiter)

        # A delimiter must appear in pairs: opening and closing.
        if len(parts) % 2 == 0:
            raise ValueError(
                f"Invalid Markdown: unmatched closing delimiter {delimiter!r} "
                f"in {node.text!r}"
            )

        for i, part in enumerate(parts):
            if not part:
                continue

            if i % 2 == 0:
                new_nodes.append(TextNode(part, TextType.TEXT))
            else:
                new_nodes.append(TextNode(part, text_type))

    return new_nodes
