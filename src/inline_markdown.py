from textnode import TextNode, TextType
import re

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

def extract_markdown_images(text: str) -> list[tuple[str, str]]:
    pattern = r"!\[([^\[\]]*)\]\(([^\(\)]*)\)"
    matches = re.findall(pattern, text)
    return matches


def extract_markdown_links(text: str) -> list[tuple[str, str]]:
    pattern = r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)"
    matches = re.findall(pattern, text)
    return matches

def split_nodes_image(old_nodes: list[TextNode]) -> list[TextNode]:

    new_nodes = []
 
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
           new_nodes.append(node)
           continue

        remaining_text = node.text

        # while remaining_text contains a Markdown image
        while True:
            images = extract_markdown_images(remaining_text)

            if not images:
               break

            alt_text, image_url = images[0]

            image_markdown = "![" + alt_text + "](" + image_url + ")"
            image_start = remaining_text.index(image_markdown)

            # Get text before the start of the image
            text_before_image = remaining_text[:image_start]
            if text_before_image:
               new_nodes.append(TextNode(text_before_image, TextType.TEXT))

            new_nodes.append(TextNode(alt_text, TextType.IMAGE, image_url))

            # Advance remaining_text after image_markdown
            remaining_text = remaining_text[image_start + len(image_markdown):]

        if remaining_text:
           new_nodes.append(TextNode(remaining_text, TextType.TEXT))

    return new_nodes

def split_nodes_link(old_nodes: list[TextNode]) -> list[TextNode]:

    new_nodes = []

    for node in old_nodes:
        if node.text_type != TextType.TEXT:
           new_nodes.append(node)
           continue

        remaining_text = node.text

        # while remaining_text contains a Markdown image
        while True:
            links = extract_markdown_links(remaining_text)

            if not links:
               break

            link_text, link_url = links[0]

            link_markdown = "[" + link_text + "](" + link_url + ")"
            link_start = remaining_text.index(link_markdown)

            # Get text before the start of the image
            text_before_link = remaining_text[:link_start]

            if text_before_link:
               new_nodes.append(TextNode(text_before_link, TextType.TEXT))

            new_nodes.append(TextNode(link_text, TextType.LINK, link_url))

            # Advance remaining_text after image_markdown
            remaining_text = remaining_text[link_start + len(link_markdown):]

        if remaining_text:
           new_nodes.append(TextNode(remaining_text, TextType.TEXT))

    return new_nodes

def text_to_textnodes(text: str) -> list[TextNode]:
    delimiters = ["**", "_", "`"]
    results = [TextNode(text, TextType.TEXT)]
    for delimiter in delimiters:
        match delimiter:
            case "**":
                text_type = TextType.BOLD
            case "_":
                text_type = TextType.ITALIC
            case "`":
                text_type = TextType.CODE
            case _:
                raise ValueError(f"Unknown delimiter {delimiter}")
        results = split_nodes_delimiter(results, delimiter, text_type)
    results = split_nodes_image(results)
    results = split_nodes_link(results)
    print(f"\nfinal results={results}\n")
    return results