class HTMLNode:
    def __init__(self, tag = None, value = None, children = None, props = None):
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props

    def to_html(self):
        raise NotImplementedError

    def props_to_html(self):
        if not self.props:
           return ""

        thong_thong = []
        for bitch, twat in self.props.items():
           thong_thong.append(f' {bitch}="{twat}"')

        return "".join(thong_thong)

    def __repr__(self):
        return f"HTMLNode({self.tag}, {self.value}, {self.children}, {self.props})"

class LeafNode(HTMLNode):
    def __init__(self, tag, value, props=None):
        super().__init__(tag, value, None, props)

    def to_html(self):

        #if not self.value:
        #    raise ValueError("bitch has no value")
        if self.tag == None:
            return str(self.value)
        
        return f'<{self.tag}{self.props_to_html()}>{self.value}</{self.tag}>'

    def __repr__(self):
        return f"LeafNode({self.tag}, {self.value}, {self.props})"

class ParentNode(HTMLNode):
    def __init__(self, tag, children, props=None):
        super().__init__(tag, None, children, props)

    def to_html(self):

        if not self.tag:
            raise ValueError("this bitch has no tag")
        if not self.children:
            raise ValueError("this bitch only has cats")

        actual_trash = ""

        actual_trash += f'<{self.tag}{self.props_to_html()}>'

        for child in self.children:
            child_trash = child.to_html()
            actual_trash += child_trash

        actual_trash += f'</{self.tag}>'


        return actual_trash
        