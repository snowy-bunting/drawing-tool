import numpy as np
from PIL import Image, ImageDraw

def draw_grid(draw, img, interval=100, shade=0):
    width, height = img.size
    fill = (shade,shade,shade)
    for x in range(0, width + 1, interval):
        draw.line([(x, 0), (x, height)], fill=fill)
    for y in range(0, height + 1, interval):
        draw.line([(0, y), (width, y)], fill=fill)

def find_distance(p0, p1):
    return np.sqrt(np.sum((p0 - p1)**2))

def centripetal_catmull_rom(p0, p1, p2, p3):
    b0, b3 = p1, p2
    s0, s1, s2 = np.sqrt(find_distance(p0, p1)), np.sqrt(find_distance(p1, p2)), np.sqrt(find_distance(p2, p3))
    b1 = (((p1 - p0) / s0) * (s1 / (s0 + s1)) + ((p2 - p1) / s1) * (s0 / (s0 + s1))) * (s1 / 3) + b0
    b2 = b3 - (((p2 - p1) / s1) * (s2 / (s1 + s2)) + ((p3 - p2) / s2) * (s1 / (s1 + s2))) * (s1 / 3)
    return b0, b1, b2, b3

def cubic_bezier_equation(t, p0, p1, p2, p3):
    u = 1 - t
    return (u**3 * p0) + 3 * (u**2 * t * p1) + 3 * (u * t**2 * p2) + (t**3 * p3)

def calculate_curve(p0, p1, p2, p3, steps=100):
    np0, np1, np2, np3 = np.asarray(p0, dtype=float), np.asarray(p1, dtype=float), np.asarray(p2, dtype=float), np.asarray(p3, dtype=float)
    b0, b1, b2, b3 = centripetal_catmull_rom(np0, np1, np2, np3)
    t = np.linspace(0, 1, steps + 1)[:, np.newaxis]
    points = cubic_bezier_equation(t, b0, b1, b2, b3)
    return [tuple(pt) for pt in points.tolist()]

def draw_curve(draw, control_points, fill=(0, 0, 0), steps=100):
    if len(control_points) < 4:
        return
    for n in range(0, len(control_points) - 3):
        p0, p1, p2, p3 = control_points[n], control_points[n+1], control_points[n+2], control_points[n+3]
        curved_points = calculate_curve(p0, p1, p2, p3, steps=steps)
        draw.line(curved_points, fill=fill, width=4, joint="curve")

def main():
    width, height = 1584, 396
    img = Image.new("RGB", (width, height), color=(250, 246, 238))
    draw = ImageDraw.Draw(img)

    draw_grid(draw, img, 25, 218)
    draw_grid(draw, img, 100, 154)

    draw_curve(draw, [(1200, 396), (1200, 250), (1212, 188), (1400, 188), (1425, 125), (1425, 0)], (48,105,152))
    draw_curve(draw, [], (255, 212, 59))
    p0 = (0, 0)
    p1 = (50, 175)
    p2 = (150, 25)
    p3 = (200, 200)
    p4 = (500, 4)
    p5 = (1, 350)
    p6 = (1400, 70)
    p7 = (1450, 298)
    draw_curve(draw, [p0, p1, p2, p3, p4, p5, p6, p7], (222,49,99))

    img.save("python.png")

if __name__ == "__main__":
    main()