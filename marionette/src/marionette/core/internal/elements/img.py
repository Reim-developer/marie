from dataclasses import dataclass
from marionette.core.internal.utils import attrs
from marionette.core.internal.nodes import Element
from typing import Never, ClassVar


@dataclass(kw_only=True)
class Img(Element[Never]):
	tag: ClassVar[str] = "img"
	void: ClassVar[bool] = True
	src: str
	alt: str | None = None
	class_: str | None = None
	id: str | None = None

	@property
	def attrs_str(self) -> str:
		return attrs(src=self.src, alt=self.alt, class_=self.class_, id=self.id)
