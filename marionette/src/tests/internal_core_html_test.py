from marionette.core.internal.html import Html
from marionette.core.internal.body import Body
from marionette.core.internal.head import Head
from marionette.core.internal.elements.img import Img
from marionette.core.internal.elements.title import Title
from pytest import raises


def _samples_html() -> str:
	return '<!DOCTYPE html><html lang="vi"><head><title>my html</title></head><body><img src="001.png" alt="my image" class="my_class" id="my_id"></body></html>'


def test_img_void_rejects_text() -> None:
	with raises(ValueError, match="void element"):
		Img(src="001.png", text="Not Allowed Text")


def test_img_void_rejects_children() -> None:
	with raises(ValueError, match="void element"):
		Img(
			src="001.png",
			text="Not Allowed Text",
			children=(Title(text="Why?"),),  # type: ignore
		)


def test_serialized_html_bytes() -> None:
	EXPECTED: bytes = _samples_html().encode("utf-8")

	html = Html(
		lang="vi",
		head=Head(children=(Title(text="my html"),)),
		body=Body(
			children=(
				Img(
					src="001.png", alt="my image", class_="my_class", id="my_id"
				),
			)
		),
	)

	assert html.serialized_bytes == EXPECTED


def test_serialized_html_str() -> None:
	EXPECTED = _samples_html()
	html = Html(
		lang="vi",
		head=Head(children=(Title(text="my html"),)),
		body=Body(
			children=(
				Img(
					src="001.png", alt="my image", class_="my_class", id="my_id"
				),
			)
		),
	)

	assert html.serialized == EXPECTED
