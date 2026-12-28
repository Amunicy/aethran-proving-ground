import os
import tempfile
from PIL import Image
from calc.image_grid import make_contact_sheet

def test_output_size():
    with tempfile.TemporaryDirectory() as tmp:
        paths = []
        for i in range(4):
            p = os.path.join(tmp, f"img{i}.png")
            Image.new('RGB', (100, 100), (i*60, 0, 0)).save(p)
            paths.append(p)
        out = os.path.join(tmp, "out.png")
        make_contact_sheet(paths, out)
        with Image.open(out) as im:
            assert im.size == (320, 216)

def test_red_horizontal_center():
    with tempfile.TemporaryDirectory() as tmp:
        p = os.path.join(tmp, "red.png")
        Image.new('RGB', (50, 100), (255, 0, 0)).save(p)
        out = os.path.join(tmp, "out.png")
        make_contact_sheet([p], out, tile_size=96, columns=1, padding=0)
        with Image.open(out) as im:
            # check center 48x96 red: left pad 24 white, red starts at 24
            assert im.getpixel((23, 0)) == (255, 255, 255)
            assert im.getpixel((24, 0)) == (255, 0, 0)

def test_blue_vertical_center():
    with tempfile.TemporaryDirectory() as tmp:
        p = os.path.join(tmp, "blue.png")
        Image.new('RGB', (100, 50), (0, 0, 255)).save(p)
        out = os.path.join(tmp, "out.png")
        make_contact_sheet([p], out, tile_size=96, columns=1, padding=0)
        with Image.open(out) as im:
            assert im.getpixel((0, 23)) == (255, 255, 255)
            assert im.getpixel((0, 24)) == (0, 0, 255)

def test_transparent():
    with tempfile.TemporaryDirectory() as tmp:
        p = os.path.join(tmp, "trans.png")
        Image.new('RGBA', (100, 100), (255, 0, 0, 0)).save(p)
        out = os.path.join(tmp, "out.png")
        make_contact_sheet([p], out, tile_size=96, columns=1, padding=0, background=(128, 128, 128))
        with Image.open(out) as im:
            assert im.getpixel((0, 0)) == (128, 128, 128)

def test_green_second_row():
    with tempfile.TemporaryDirectory() as tmp:
        paths = []
        for i in range(4):
            p = os.path.join(tmp, f"img{i}.png")
            color = (0, 255, 0) if i == 3 else (0, 0, 0)
            Image.new('RGB', (96, 96), color).save(p)
            paths.append(p)
        out = os.path.join(tmp, "out.png")
        make_contact_sheet(paths, out)
        with Image.open(out) as im:
            assert im.getpixel((8, 112)) == (0, 255, 0)  # first of second row

def test_padding_background():
    with tempfile.TemporaryDirectory() as tmp:
        p = os.path.join(tmp, "img.png")
        Image.new('RGB', (96, 96), (0, 0, 0)).save(p)
        out = os.path.join(tmp, "out.png")
        make_contact_sheet([p], out, tile_size=96, columns=1, padding=8, background=(200, 200, 200))
        with Image.open(out) as im:
            assert im.size == (112, 112)
            assert im.getpixel((0, 0)) == (200, 200, 200)

def test_empty_raises():
    with tempfile.TemporaryDirectory() as tmp:
        out = os.path.join(tmp, "out.png")
        try:
            make_contact_sheet([], out)
        except ValueError:
            pass
        else:
            assert False
