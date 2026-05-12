import markdown


def parse_markdown(content):

    html = markdown.markdown(content)

    return html
