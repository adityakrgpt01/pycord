"""
The MIT License (MIT)

Copyright (c) 2021-present Pycord Development

Permission is hereby granted, free of charge, to any person obtaining a
copy of this software and associated documentation files (the "Software"),
to deal in the Software without restriction, including without limitation
the rights to use, copy, modify, merge, publish, distribute, sublicense,
and/or sell copies of the Software, and to permit persons to whom the
Software is furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in
all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS
OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING
FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER
DEALINGS IN THE SOFTWARE.
"""

from discord.embeds import Embed, EmbedAuthor, EmbedFooter, EmbedMedia

AUTHOR_PAYLOAD = {
    "name": "some name",
    "icon_url": "https://someurl",
    "proxy_icon_url": "https://proxy-url",
    "url": "https://a",
}

FOOTER_PAYLOAD = {
    "text": "hi",
    "icon_url": "https://icon",
    "proxy_icon_url": "https://proxy",
}

IMAGE_PAYLOAD = {
    "url": "https://img",
    "proxy_url": "https://pimg",
    "height": 10,
    "width": 20,
}

THUMBNAIL_PAYLOAD = {
    "url": "https://th",
    "proxy_url": "https://pth",
    "height": 3,
    "width": 4,
}

VIDEO_PAYLOAD = {
    "url": "https://vid",
    "proxy_url": "https://pvid",
    "height": 5,
    "width": 6,
}


def test_embed_author_roundtrip_preserves_proxy_icon_url():
    author = EmbedAuthor.from_dict(AUTHOR_PAYLOAD)
    assert author.proxy_icon_url == AUTHOR_PAYLOAD["proxy_icon_url"]
    assert author.to_dict() == AUTHOR_PAYLOAD


def test_embed_footer_roundtrip_preserves_proxy_icon_url():
    footer = EmbedFooter.from_dict(FOOTER_PAYLOAD)
    assert footer.proxy_icon_url == FOOTER_PAYLOAD["proxy_icon_url"]
    assert footer.to_dict() == FOOTER_PAYLOAD


def test_embed_author_to_dict_omits_unset_proxy_icon_url():
    author = EmbedAuthor(name="some name", url="https://a", icon_url="https://someurl")
    assert "proxy_icon_url" not in author.to_dict()


def test_embed_footer_to_dict_omits_unset_proxy_icon_url():
    footer = EmbedFooter(text="hi", icon_url="https://icon")
    assert "proxy_icon_url" not in footer.to_dict()


def test_embed_author_setter_preserves_proxy_icon_url():
    embed = Embed(title="t")
    embed.author = EmbedAuthor.from_dict(AUTHOR_PAYLOAD)

    assert embed.author is not None
    assert embed.author.proxy_icon_url == AUTHOR_PAYLOAD["proxy_icon_url"]
    assert embed.to_dict()["author"] == AUTHOR_PAYLOAD


def test_embed_footer_setter_preserves_proxy_icon_url():
    embed = Embed(title="t")
    embed.footer = EmbedFooter.from_dict(FOOTER_PAYLOAD)

    assert embed.footer is not None
    assert embed.footer.proxy_icon_url == FOOTER_PAYLOAD["proxy_icon_url"]
    assert embed.to_dict()["footer"] == FOOTER_PAYLOAD


def test_embed_from_dict_roundtrip_preserves_proxy_fields():
    payload = {
        "title": "t",
        "author": AUTHOR_PAYLOAD,
        "footer": FOOTER_PAYLOAD,
        "image": IMAGE_PAYLOAD,
        "thumbnail": THUMBNAIL_PAYLOAD,
        "video": VIDEO_PAYLOAD,
        "provider": {"name": "prov", "url": "https://prov"},
    }
    embed = Embed.from_dict(payload)
    data = embed.to_dict()

    assert data["author"] == AUTHOR_PAYLOAD
    assert data["footer"] == FOOTER_PAYLOAD
    assert data["image"] == IMAGE_PAYLOAD
    assert data["thumbnail"] == THUMBNAIL_PAYLOAD
    assert data["video"] == VIDEO_PAYLOAD
    assert data["provider"] == payload["provider"]
    assert embed.author is not None
    assert embed.author.proxy_icon_url == AUTHOR_PAYLOAD["proxy_icon_url"]
    assert embed.footer is not None
    assert embed.footer.proxy_icon_url == FOOTER_PAYLOAD["proxy_icon_url"]


def test_embed_copy_preserves_proxy_fields_after_setters():
    embed = Embed.from_dict(
        {
            "title": "t",
            "author": AUTHOR_PAYLOAD,
            "footer": FOOTER_PAYLOAD,
            "image": IMAGE_PAYLOAD,
            "thumbnail": THUMBNAIL_PAYLOAD,
        }
    )
    embed.author = EmbedAuthor.from_dict(AUTHOR_PAYLOAD)
    embed.footer = EmbedFooter.from_dict(FOOTER_PAYLOAD)
    embed.image = EmbedMedia.from_dict(IMAGE_PAYLOAD)
    embed.thumbnail = EmbedMedia.from_dict(THUMBNAIL_PAYLOAD)

    copied = embed.copy()
    data = copied.to_dict()

    assert data["author"] == AUTHOR_PAYLOAD
    assert data["footer"] == FOOTER_PAYLOAD
    assert data["image"] == IMAGE_PAYLOAD
    assert data["thumbnail"] == THUMBNAIL_PAYLOAD
    assert copied.author is not None
    assert copied.author.proxy_icon_url == AUTHOR_PAYLOAD["proxy_icon_url"]
    assert copied.footer is not None
    assert copied.footer.proxy_icon_url == FOOTER_PAYLOAD["proxy_icon_url"]
    assert copied.image is not None
    assert copied.image.proxy_url == IMAGE_PAYLOAD["proxy_url"]
    assert copied.thumbnail is not None
    assert copied.thumbnail.proxy_url == THUMBNAIL_PAYLOAD["proxy_url"]


def test_embed_media_roundtrip_preserves_proxy_url_and_dimensions():
    media = EmbedMedia.from_dict(IMAGE_PAYLOAD)
    assert media.proxy_url == IMAGE_PAYLOAD["proxy_url"]
    assert media.height == IMAGE_PAYLOAD["height"]
    assert media.width == IMAGE_PAYLOAD["width"]
    assert media.to_dict() == IMAGE_PAYLOAD


def test_embed_media_to_dict_omits_unset_proxy_fields():
    media = EmbedMedia("https://img")
    assert media.to_dict() == {"url": "https://img"}


def test_embed_image_and_thumbnail_setters_preserve_media_fields():
    embed = Embed.from_dict({"image": IMAGE_PAYLOAD, "thumbnail": THUMBNAIL_PAYLOAD})

    embed.image = embed.image
    embed.thumbnail = embed.thumbnail

    assert embed.image is not None
    assert embed.image.proxy_url == IMAGE_PAYLOAD["proxy_url"]
    assert embed.image.height == IMAGE_PAYLOAD["height"]
    assert embed.image.width == IMAGE_PAYLOAD["width"]
    assert embed.thumbnail is not None
    assert embed.thumbnail.proxy_url == THUMBNAIL_PAYLOAD["proxy_url"]
    assert embed.thumbnail.height == THUMBNAIL_PAYLOAD["height"]
    assert embed.thumbnail.width == THUMBNAIL_PAYLOAD["width"]
    assert embed.to_dict()["image"] == IMAGE_PAYLOAD
    assert embed.to_dict()["thumbnail"] == THUMBNAIL_PAYLOAD
