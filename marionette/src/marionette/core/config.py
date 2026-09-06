from dataclasses import dataclass, asdict, field
from tomli_w import dumps


@dataclass
class Project:
	name: str
	version: str


@dataclass
class ImageSpec:
	alt: bool = True


@dataclass
class PageSpec:
	images: int = 0
	image: ImageSpec = field(default_factory=ImageSpec)


@dataclass
class SiteSpec:
	pages: int = 1
	page: PageSpec = field(default_factory=PageSpec)


@dataclass
class Output:
	to: str


@dataclass
class MarionetteConfig:
	project: Project
	output: Output
	site: SiteSpec

	@staticmethod
	def default() -> MarionetteConfig:
		return MarionetteConfig(
			project=Project(name="my project", version="0.0.1"),
			output=Output(to=".marionette-generated"),
			site=SiteSpec(),
		)

	@property
	def toml_str(self) -> str:
		return dumps(asdict(self))
