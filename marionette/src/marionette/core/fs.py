from typing import LiteralString
from pathlib import Path

_MARIONETTE_CONFIG: LiteralString = ".marionette.toml"


class MarionetteFs:
	def __init__(self, start_path: Path = Path.cwd()) -> None:
		self.start_path = start_path

	@property
	def current_dir(self) -> Path:
		return Path.cwd()

	def config_file(self) -> Path | None:
		for directory in (self.start_path, *self.start_path.parents):
			for child in directory.iterdir():
				if (
					child.is_file()
					and child.name.casefold() == _MARIONETTE_CONFIG
				):
					return child

		return None

	def write_file(self, path: Path, content: str) -> None:
		"""
		Invariant:
		Caller must handle the exception when open or/and write file has
		failed.
		"""

		with open(path, mode="w", encoding="utf-8") as f:
			f.write(content)

	def create_file(self, path: Path) -> None:
		"""
		Invariant: Caller must handle the exception
		of `path.touch`
		"""
		if not path.exists():
			path.touch(exist_ok=True)

	def empty_config(self) -> bool:
		config = self.config_file()
		return config is not None and config.stat().st_size == 0

	def has_config(self) -> bool:
		return self.config_file() is not None

	@staticmethod
	def config_name() -> LiteralString:
		return _MARIONETTE_CONFIG
