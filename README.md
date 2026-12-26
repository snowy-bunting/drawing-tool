# Drawing software for custom images

[![License: MIT](https://img.shields.io/github/license/snowy-bunting/drawing-tool)](LICENSE.txt)

![Example output: alternate parameterisations in Catmull-Rom splining](./assets/banner.png)

Welcome!

This Python tool accepts any number of co-ordinates on a graph and draws a smooth, curved line through all of them, in the order they were given. It has a variable named alpha, which can be adjusted to make the curve tighter or looser.

I'm making this software partly because I wanted to learn how to combine my love for drawing with my love for programming, and partly because I wanted a LinkedIn banner that actually shows people what I can do.

My end goal is to create a tool that can generate respectable hand-drawn style images, including:
- realistic pen or pencil strokes
- blended watercolour or pencil shading
- overlaid paper grain

I have a LOT to learn before I implement all these features, but that's part of the fun! For now, I've written my own curve interpolator from scratch to better understand the maths behind Bezier curves and spline interpolation. It'd hardly be a work I can be proud of if I just imported all the tools without understanding any of them, right?

Take a look around, and I hope you have fun drawing. More features to come!

## Currently implemented
- **Catmull-Rom interpolator**: curve tool that accepts any number of points and has a modifiable alpha value

## Language and dependencies
### Python
- numpy
- pillow

## Installation and usage
1. Clone the repository and install dependencies

```bash
git clone https://github.com/snowy-bunting/drawing-tool.git
cd drawing-tool
pip install -r requirements.txt
```

2. Run the script (defaults to 'test.png' for export filename)

Running the script as-is should produce the banner image at the top of this README.md file. All outputs appear in the "outputs/" directory.

```bash
python draw.py
python draw.py custom_output.png
```

3. Edit the script

Open `draw.py` and find the following code (around lines 64-77):

```python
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
        draw.circle(point, radius=6, fill="black")
    img.save(filename)
    sys.exit(0)
    """
```

Delete the triple quotes `"""` on the first and last lines of the code block.

Run `python draw.py` in the terminal to see it automatically generate a curved line through a set of ten randomised points. You can run it repeatedly to keep generating new lines through new points.

Here are my favourite examples of some of these randomly generated lines. The black dots are the control points that the curve had to pass through.

![Example output 1: smooth curve passing through ten random points](./assets/example1.png)

![Example output 2: smooth curve passing through ten random points](./assets/example2.png)

![Example output 3: smooth curve passing through ten random points](./assets/example3.png)

![Example output 4: smooth curve passing through ten random points](./assets/example4.png)

4. Play around!

To change what the program draws, go into `main()` in `draw.py` and add, edit, or remove draw commands. Don't forget to comment or remove `sys.exit(0)` from the code in Step 3!

You can use `draw_grid()` and `draw_curve()` to test out the functions I've written from scratch. Co-ordinates are entered in as tuples of `(x, y)` where `(0, 0)` starts at the top left corner and x moves you right while y moves you down.

```python
# draw_grid(draw, img, int_for_space_between_grid_lines, (R,G,B))
draw_grid(draw, img, 50, (0,0,0))
# draw_curve(draw, [list of tuples representing co-ordinates], (R,G,B), int_for_stroke_width, alpha_as_a_decimal_between_0_and_1)
draw_curve(draw, [(0, 0), (50, 175), (175, 50), (200, 200)], (255,0,0), 3, 0.25)
```

## In development
- A GUI to draw by clicking on the image (and seeing a live update)

## Author
Hi! my name's Harry Su. Nice to meet you!

[Meet me on LinkedIn](https://www.linkedin.com/in/harry-h-su/)

## Licensing

This project is licensed under the terms of the GNU General Public License.