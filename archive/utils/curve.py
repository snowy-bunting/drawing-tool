import numpy as np
from PIL import Image, ImageDraw
from random import randint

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

def random_curve(draw, img, point_count=10, show_points=False, fill="black", line_width=8, alpha=0.5, steps=500):
    width, height = img.size
    random_curve = []
    for n in range(point_count):
        random_point = (randint(0, width), randint(0, height))
        random_curve.append(random_point)
    draw_curve(draw, random_curve, fill, line_width, alpha, steps)
    if show_points:
        for point in random_curve:
            draw.circle(point, radius=line_width*1.5, fill=fill)