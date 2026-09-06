from dataclasses import dataclass
from typing import ClassVar, Never
from marionette.core.internal.nodes import Element


@dataclass(kw_only=True)
class Title(Element[Never]):
	tag: ClassVar[str] = "title"
