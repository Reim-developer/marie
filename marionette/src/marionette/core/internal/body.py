from dataclasses import dataclass
from typing import ClassVar
from .elements.img import Img
from .nodes import Element


@dataclass(kw_only=True)
class Body(Element[Img]):
	tag: ClassVar[str] = "body"
