import argparse
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from utils import curve, grid

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("image_filename", nargs="?", default="test.png", help="Name of file the generated image will export to")
    args = parser.parse_args()
    filename = Path(f"outputs/{args.image_filename}")
    filename.parent.mkdir(parents=True, exist_ok=True)

    width, height = 3168, 792
    img = Image.new("RGB", (width, height), color=(250, 246, 238))
    draw = ImageDraw.Draw(img)
    # set these font styles for later use
    h1 = ImageFont.load_default(size=100)
    h2 = ImageFont.load_default(size=60)
    p = ImageFont.load_default(size=40)

    """
# STEP 3 from README.md: Uncomment this code (delete the triple quotes above and below)
    import sys
    curve.random_curve(draw, img)
    img.save(filename)
    sys.exit(0)
    """

    grid.draw_grid(draw, img, 40, (228,228,228))
    grid.draw_grid(draw, img, 200, (174,174,174))

    # published Catmull-Rom test points (Matthias Geier's Splines in Euclidean Space and Beyond)
    test_raw = [(0, 0), (0, 0.5), (1.5, 1.5), (1.6, 1.5), (3, 0.2), (3, 0)]
    test_points = []
    for point in test_raw:
        # scaled up and shifted horizontally for visibility
        # vertically inverted so y = 0 is at the bottom of the image
        test_points.append((point[0] * 460 + 1610, height - point[1] * 460))
    # plot out three curves with alpha = 0, 0.5, and 1 for demo purposes
    curve.draw_curve(draw, test_points, "green", 8, 0, 2000)
    curve.draw_curve(draw, test_points, "blue", 8, 0.5, 2000)
    curve.draw_curve(draw, test_points, "red", 8, 1, 2000)
    # mark where the original control points were
    for point in test_points:
        draw.circle(point, radius=12, fill="black")
    # co-ordinate labels have to be manually entered to avoid overlaps with graph lines and visibility issues
    draw.text((1640, 730), f"{test_points[0]}", fill="black", font=p)
    draw.text((1370, 500), f"{test_points[1]}", fill="black", font=p)
    draw.text((2026, 40), f"{test_points[2]}", fill="black", font=p)
    draw.text((2366, 40), f"{test_points[3]}", fill="black", font=p)
    draw.text((2720, 670), f"{test_points[4]}", fill="black", font=p)
    draw.text((2760, 730), f"{test_points[5]}", fill="black", font=p)

    # draw a key
    draw.text((2106, 402), "alpha values:", fill="black", font=p)
    draw.rectangle([(2136, 478), (2176, 518)], fill="green", outline="black", width=2)
    draw.text((2206, 468), "uniform (0)", fill="black", font=p)
    draw.rectangle([(2136, 544), (2176, 584)], fill="blue", outline="black", width=2)
    draw.text((2206, 534), "centripetal (0.5)", fill="black", font=p)
    draw.rectangle([(2136, 610), (2176, 650)], fill="red", outline="black", width=2)
    draw.text((2206, 600), "chordal (1)", fill="black", font=p)

    # caption the image
    draw.text((234, 46), "Catmull-Rom interpolator", fill="black", font=h1)
    draw.text((374, 170), "written and rendered from scratch", fill="black", font=h2)
    draw.text((894, 250), "using NumPy and Pillow", fill="black", font=h2)
    draw.text((864, 364), "by Harry Su", fill="black", font=h2)

    img.save(filename)

if __name__ == "__main__":
    main()