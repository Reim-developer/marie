from typing import Protocol, ClassVar, Generic, TypeVar
from dataclasses import dataclass


class HtmlNode(Protocol):
	@property
	def serialized(self) -> str: ...


CT = TypeVar("CT", bound=HtmlNode)


@dataclass(kw_only=True)
class Element(HtmlNode, Generic[CT]):
	tag: ClassVar[str]
	void: ClassVar[bool] = False
	text: str = ""
	children: tuple[CT, ...] = ()

	def __post_init__(self) -> None:
		if self.void and (self.text or self.children):
			raise ValueError(
				f"{self.tag} is a void element: no text, no children."
			)

	@property
	def attrs_str(self) -> str:
		return ""

	@property
	def serialized(self) -> str:
		if self.void:
			return f"<{self.tag}{self.attrs_str}>"

		inner = self.text + "".join(c.serialized for c in self.children)

		return f"<{self.tag}{self.attrs_str}>{inner}</{self.tag}>"
