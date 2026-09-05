from dataclasses import dataclass
from .nodes import HtmlNode


@dataclass()
class Body:
	children: tuple[HtmlNode, ...]

	@property
	def serialized(self) -> str:
		children = "".join(child.serialized for child in self.children)

		return f"<body>{children}</body>"
