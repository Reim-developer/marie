from marionette.core.internal.html import Html, Head, Body  # type: ignore
from marionette.core.internal.img import Img  # type: ignore
from typing import LiteralString


def test_serialized_html() -> None:
	EXPECTED: LiteralString = '<!DOCTYPE html><html lang="vi"><head><title>my html</title></head><body><img src="001.png" alt="my image" class_="my_class" id="my_id"></body></html>'

	html = Html(
		lang="vi",
		head=Head(title="my html"),
		body=Body(
			children=(
				Img(
					src="001.png", alt="my image", class_="my_class", id="my_id"
				),
			)
		),
	)

	assert html.serialized == EXPECTED
