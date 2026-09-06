from dataclasses import dataclass
from .body import Body
from .head import Head


@dataclass()
class Html:
	lang: str
	head: Head
	body: Body

	@property
	def serialized(self) -> str:
		return (
			"<!DOCTYPE html>"
			f'<html lang="{self.lang}">'
			f"{self.head.serialized}"
			f"{self.body.serialized}"
			f"</html>"
		)

	@property
	def serialized_bytes(self) -> bytes:
		return self.serialized.encode("utf-8")
