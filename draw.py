import argparse
import numpy as np
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

def draw_grid(draw, img, interval=100, fill="black", line_width=1):
    width, height = img.size
    for x in range(0, width + 1, interval): # draws vertical grid lines across page
        draw.line([(x, 0), (x, height)], fill=fill, width=line_width)
    for y in range(0, height + 1, interval): # draws horizontal grid lines across page
        draw.line([(0, y), (width, y)], fill=fill, width=line_width)

def catmull_rom(p0, p1, p2, p3, alpha=0.5): # alpha defaults to 0.5 for smooth, non-looping curves
    # accepts 4 points (ndarrays) and calculates 4 new points for a cubic Bezier equation to draw the desired curve
    b0, b3 = p1, p2
    s_raw = (np.linalg.norm(p0 - p1)**alpha, np.linalg.norm(p1 - p2)**alpha, np.linalg.norm(p2 - p3)**alpha)
    s0, s1, s2 = [1e-100 if s == 0 else s for s in s_raw] # s = 0 would cause a divide by 0 error so we approximate with a very small number
    b1 = (((p1 - p0) / s0) * (s1 / (s0 + s1)) + ((p2 - p1) / s1) * (s0 / (s0 + s1))) * (s1 / 3) + b0
    b2 = b3 - (((p2 - p1) / s1) * (s2 / (s1 + s2)) + ((p3 - p2) / s2) * (s1 / (s1 + s2))) * (s1 / 3)
    return b0, b1, b2, b3

def cubic_bezier_equation(t, p0, p1, p2, p3):
    u = 1 - t
    return (u**3 * p0) + 3 * (u**2 * t * p1) + 3 * (u * t**2 * p2) + (t**3 * p3)

def calculate_curve(p0, p1, p2, p3, alpha=0.5, steps=100):
    # convert tuples to ndarrays
    np0, np1, np2, np3 = np.asarray(p0, dtype=float), np.asarray(p1, dtype=float), np.asarray(p2, dtype=float), np.asarray(p3, dtype=float)
    b0, b1, b2, b3 = catmull_rom(np0, np1, np2, np3, alpha)
    # t is a 2D ndarray containing a column of fractions representing steps along the curve
    t = np.linspace(0, 1, steps + 1)[:, np.newaxis]
    # points is a 2D ndarray containing x and y coords for each step along the curve stored in t
    points = cubic_bezier_equation(t, b0, b1, b2, b3)
    return [tuple(pt) for pt in points.tolist()] # revert to tuples for type predictability

def draw_curve(draw, control_points, fill="black", width=8, alpha=0.5, steps=500):
    if len(control_points) < 2: # we need at least 2 points to draw a curve between them
        return
    points = list(control_points) # create new variable to avoid mutating control_points
    # pad the list with extra control points on the end so all inputted points are connected in the curve
    points.insert(0, points[0])
    points.append(points[-1])
    curve_points = []
    for n in range(0, len(points) - 3):
        # move through the points and plot each arc step by step
        p0, p1, p2, p3 = points[n], points[n+1], points[n+2], points[n+3]
        arc_points = calculate_curve(p0, p1, p2, p3, alpha, steps=steps)
        curve_points += arc_points
    # draw all points together to smoothly join the arcs with joint="curve"
    draw.line(curve_points, fill=fill, width=width, joint="curve")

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
    from random import randint
    import sys
    random_curve = []
    for n in range(10):
        random_point = (randint(0, width), randint(0, height))
        random_curve.append(random_point)
    draw_curve(draw, random_curve)
    for point in random_curve:
        draw.circle(point, radius=12, fill="black")
    img.save(filename)
    sys.exit(0)
    """

    draw_grid(draw, img, 40, (228,228,228))
    draw_grid(draw, img, 200, (174,174,174))

    # published Catmull-Rom test points (Matthias Geier's Splines in Euclidean Space and Beyond)
    test_raw = [(0, 0), (0, 0.5), (1.5, 1.5), (1.6, 1.5), (3, 0.2), (3, 0)]
    test_points = []
    for point in test_raw:
        # scaled up and shifted horizontally for visibility
        # vertically inverted so y = 0 is at the bottom of the image
        test_points.append((point[0] * 460 + 1610, height - point[1] * 460))
    # plot out three curves with alpha = 0, 0.5, and 1 for demo purposes
    draw_curve(draw, test_points, "green", 8, 0, 2000)
    draw_curve(draw, test_points, "blue", 8, 0.5, 2000)
    draw_curve(draw, test_points, "red", 8, 1, 2000)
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