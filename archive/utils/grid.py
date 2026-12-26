from PIL import Image, ImageDraw

def draw_grid(draw, img, interval=100, fill="black", line_width=1):
    width, height = img.size
    for x in range(0, width + 1, interval): # draws vertical grid lines across page
        draw.line([(x, 0), (x, height)], fill=fill, width=line_width)
    for y in range(0, height + 1, interval): # draws horizontal grid lines across page
        draw.line([(0, y), (width, y)], fill=fill, width=line_width)