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
			f"<head>"
			f"<title>{self.head.title}</title>"
			f"</head>"
			f"{self.body.serialized}"
			f"</html>"
		)
