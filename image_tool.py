import numpy as np
from PIL import Image, ImageDraw

def quadratic_bezier_curve_formula(t, p0, p1, p2):
    return (1 - t) ** 2 * p0 + 2 * (1 - t) * t * p1 + t**2 * p2

def calculate_curve(p0, p1, p2, steps=100):
    np0, np1, np2 = np.asarray(p0, dtype=float), np.asarray(p1, dtype=float), np.asarray(p2, dtype=float)
    t = np.linspace(0, 1, steps + 1)[:, np.newaxis]
    points = quadratic_bezier_curve_formula(t, np0, np1, np2)
    return [tuple(pt) for pt in points.tolist()]

def draw_curve(draw, p0, p1, p2, fill=(0, 0, 0), steps=100):
    curved_points = calculate_curve(p0, p1, p2, steps=steps)
    draw.line(curved_points, fill=fill, width=4, joint="curve")

def main():
    width, height = 1584, 396
    img = Image.new("RGB", (width, height), color=(250, 246, 238))
    draw = ImageDraw.Draw(img)

    p0 = (0, 0)
    p1 = (75, 25)
    p2 = (100, 100)
    draw_curve(draw, p0, p1, p2)

    img.save("test.png")

if __name__ == "__main__":
    main()
