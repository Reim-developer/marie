def attrs(**attrs: str | None) -> str:
	return "".join(
		f' {name}="{value}"'
		for name, value in attrs.items()
		if value is not None
	)
