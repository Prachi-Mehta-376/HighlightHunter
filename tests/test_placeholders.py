import shutil
import pytest
from detector import detect_highlights
from extractor import extract_text
from pdf_generator import generate_pdf
from PIL import Image


def test_detect_highlights_returns_list():
    img = Image.new("RGB", (100, 100), color="white")
    detections, _, _ = detect_highlights(img)
    assert isinstance(detections, list)
    img = Image.new("RGB", (100, 100), color="white")
    result = detect_highlights(img)
    assert isinstance(result, list)


@pytest.mark.skipif(shutil.which("tesseract") is None, reason="Tesseract binary not installed")
def test_extract_text_returns_str():
    img = Image.new("RGB", (100, 100), color="white")
    result = extract_text(img)
    assert isinstance(result, str)


def test_generate_pdf_returns_path(tmp_path):
    img = Image.new("RGB", (100, 100), color="white")
    out = str(tmp_path / "test_output.pdf")
    path = generate_pdf(img, output_path=out)
    assert isinstance(path, str)
    assert path == out