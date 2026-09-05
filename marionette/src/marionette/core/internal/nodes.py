from typing import Protocol


class HtmlNode(Protocol):
	@property
	def serialized(self) -> str: ...
