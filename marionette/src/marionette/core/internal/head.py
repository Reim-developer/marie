from dataclasses import dataclass
from typing import ClassVar
from .nodes import Element
from .elements.title import Title


@dataclass(kw_only=True)
class Head(Element[Title]):
	tag: ClassVar[str] = "head"
