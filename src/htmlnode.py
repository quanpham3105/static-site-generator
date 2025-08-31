

class HTMLNode:
    def __init__(self, tag = None, text = None, children = None, props = None):
        self.tag = tag
        self.value = text
        self.children = children
        self.props = props

    def to_html(self):
        raise NotImplementedError()
    
    def props_to_html(self):
        if self.props is None:
            return ""
        result = ""
        for key in self.props:
            result += f' {key}="{self.props[key]}"'
        return result
    
    def __repr__(self):
        return f"HTMLNode({self.tag}, {self.value}, children: {self.children}, {self.props})"
    
class LeafNode(HTMLNode):
    def __init__(self, tag, text, props=None):
        super().__init__(tag, text, None, props)

    def to_html(self):
        if self.value is None:
            raise ValueError("LeafNode must have a value")
        if self.tag is None:
            return self.value
        attrs = self.props_to_html()
        return f"<{self.tag}{attrs}>{self.value}</{self.tag}>"

        # return super().to_html()

class ParentNode(HTMLNode):
    def __init__(self, tag, children, props=None):
        super().__init__(tag, None, children, props)

    def to_html(self):
        if self.tag is None:
            raise ValueError("Object does not have a tag")
        elif self.children is None:
            raise ValueError("Children is missing value")
        else:
            result = ""

            for child in self.children:
                result += child.to_html()

            return f'<{self.tag}{self.props_to_html()}>{result}</{self.tag}>'