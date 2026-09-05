from dataclasses import dataclass
from .utils import attrs


@dataclass()
class Img:
	src: str
	alt: str | None = None
	class_: str | None = None
	id: str | None = None

	@property
	def serialized(self) -> str:
		attributes = attrs(
			src=self.src, alt=self.alt, class_=self.class_, id=self.id
		)

		return f"<img{attributes}>"
