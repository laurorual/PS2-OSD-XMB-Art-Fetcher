"""Unit tests for PS1 identification and OSD-XMB artwork resizing."""

import tempfile
import unittest
from pathlib import Path
from io import BytesIO

from PIL import Image

from artwork_utils import resize_artwork, save_artwork_image
from ps1_support import (
    PS1_VCD_HEADER_SIZE,
    PS1_VCD_SIGNATURE_OFFSET,
    extract_ps1_gameid_from_vcd,
    lookup_ps1_game_name,
    normalize_ps1_gameid,
)


class PS1SupportTests(unittest.TestCase):
    def test_normalizes_serial_for_duckstation_database(self):
        self.assertEqual(normalize_ps1_gameid("SCES_014.38"), "SCES-01438")
        self.assertEqual(normalize_ps1_gameid("slus-013.69"), "SLUS-01369")

    def test_looks_up_title_from_duckstation_database(self):
        database = {"SCES-01438": {"name": "Example PlayStation Game"}}
        self.assertEqual(
            lookup_ps1_game_name("SCES_014.38", database),
            "Example PlayStation Game",
        )

    def test_extracts_serial_from_popstarter_vcd_payload(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            vcd_path = Path(temporary_directory) / "Example.VCD"
            header = bytearray(PS1_VCD_HEADER_SIZE)
            header[PS1_VCD_SIGNATURE_OFFSET:PS1_VCD_SIGNATURE_OFFSET + 4] = b"kHn "
            payload = b"\x00" * 128 + b"BOOT = cdrom:\\SLUS_013.69;1\r\n"
            vcd_path.write_bytes(bytes(header) + payload)

            self.assertEqual(
                extract_ps1_gameid_from_vcd(vcd_path),
                "SLUS_013.69",
            )


class ArtworkResizeTests(unittest.TestCase):
    def test_icon_is_fitted_into_transparent_128_square(self):
        source = Image.new("RGB", (800, 400), "red")
        result = resize_artwork(source, "ICON0.PNG")
        self.assertEqual(result.size, (128, 128))
        self.assertEqual(result.getpixel((64, 0))[3], 0)
        self.assertEqual(result.getpixel((64, 64))[3], 255)

    def test_background_is_cropped_to_640_by_448(self):
        source = Image.new("RGB", (1920, 1080), "blue")
        result = resize_artwork(source, "PIC1.PNG")
        self.assertEqual(result.size, (640, 448))

    def test_downloaded_bytes_are_saved_at_target_dimensions(self):
        source = Image.new("RGB", (1600, 900), "green")
        buffer = BytesIO()
        source.save(buffer, format="PNG")

        with tempfile.TemporaryDirectory() as temporary_directory:
            output_path = Path(temporary_directory) / "PIC1.PNG"
            save_artwork_image(buffer.getvalue(), output_path)
            with Image.open(output_path) as saved:
                self.assertEqual(saved.size, (640, 448))
                self.assertEqual(saved.format, "PNG")


if __name__ == "__main__":
    unittest.main()
