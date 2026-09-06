def attrs(**attrs: str | None) -> str:
	return "".join(
		f' {name.removesuffix("_")}="{value}"'
		for name, value in attrs.items()
		if value is not None
	)
