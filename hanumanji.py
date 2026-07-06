import turtle as tu
from svgpathtools import svg2paths2
from svg.path import parse_path
from tqdm import tqdm


class SketchFromSVG:

    def __init__(self, path):
        self.path = path

    def hex_to_rgb(self, color):
        color = color.lstrip('#')

        if len(color) == 3:
            color = ''.join([c * 2 for c in color])

        if len(color) != 6:
            return (0, 0, 0)

        r = int(color[0:2], 16) / 255
        g = int(color[2:4], 16) / 255
        b = int(color[4:6], 16) / 255

        return r, g, b

    def load_svg(self):
        print("Loading SVG...")

        paths, attributes, svg_att = svg2paths2(self.path)

        self.width = float(svg_att["width"].replace("px", ""))
        self.height = float(svg_att["height"].replace("px", ""))

        scale_factor = 500 / max(self.width, self.height)  # AUTO SCALE FIX

        result = []

        for attr in tqdm(attributes):
            if 'd' not in attr:
                continue

            path = parse_path(attr['d'])

            color = attr.get('fill', '#000000')
            col = self.hex_to_rgb(color)

            n = len(list(path)) + 2

            points = []
            for p in (path.point(i / n) for i in range(n + 1)):
                x = (p.real - self.width / 2) * scale_factor
                y = (p.imag - self.height / 2) * scale_factor * -1
                points.append((x, y))

            result.append((points, col))

        print("SVG loaded successfully!")
        return result

    def move_to(self, x, y):
        self.pen.penup()
        self.pen.goto(x, y)
        self.pen.pendown()

    def draw(self):
        data = self.load_svg()

        self.pen = tu.Turtle()
        self.pen.speed(0)
        self.pen.hideturtle()

        screen = tu.Screen()
        screen.bgcolor("white")
        screen.setup(width=800, height=800)

        for path, col in data:
            self.pen.color(col)
            self.pen.begin_fill()

            first = True
            for x, y in path:
                if first:
                    self.move_to(x, y)
                    first = False
                else:
                    self.pen.goto(x, y)

            self.pen.end_fill()

        tu.done()


# RUN
pen = SketchFromSVG("hanumanji.svg")
pen.draw()