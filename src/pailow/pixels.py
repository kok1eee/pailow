"""Pillow のピクセル列を型付きで取り出す小さなヘルパー。

`Image.get_flattened_data()` の型注釈は float モード（F など）との union を返す。
扱うモードが分かっている箇所では、ここで int 側に絞ってから使う
（実行時は何も変換しない）。
"""

from __future__ import annotations

from typing import cast

from PIL import Image


def rgb_pixels(img: Image.Image) -> list[tuple[int, int, int]]:
    """RGB 画像のピクセルを (r, g, b) のリストで返す。"""
    return list(cast("tuple[tuple[int, int, int], ...]", img.get_flattened_data()))


def gray_pixels(img: Image.Image) -> list[int]:
    """L（8bit グレースケール）画像の画素値を int のリストで返す。"""
    return list(cast("tuple[int, ...]", img.get_flattened_data()))
