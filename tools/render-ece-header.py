"""Render the GitHub banner and its reduced-motion still with Pillow."""

from math import cos, exp, pi, sin
from pathlib import Path
from random import Random

from PIL import Image, ImageDraw, ImageFont


WIDTH, HEIGHT = 1080, 416
SCALE = 2
FRAME_COUNT = 40
ASSETS = Path(__file__).resolve().parents[1] / "assets"


def font(size, *names):
    for name in names:
        try:
            return ImageFont.truetype(name, size * SCALE)
        except OSError:
            continue
    raise OSError("Could not find a font for the banner")


def background():
    image = Image.new("RGB", (WIDTH, HEIGHT))
    colors = []
    for y in range(HEIGHT):
        for x in range(WIDTH):
            mint = max(0, 1 - ((x - 850) / 570) ** 2 - ((y - 155) / 390) ** 2) ** 2
            violet = max(0, 1 - ((x - 770) / 490) ** 2 - ((y - 414) / 220) ** 2) ** 2
            colors.append((
                round(13 + 14 * mint + 19 * violet),
                round(18 + 42 * mint + 15 * violet),
                round(31 + 39 * mint + 35 * violet),
            ))
    image.putdata(colors)
    return image.resize((WIDTH * SCALE, HEIGHT * SCALE), Image.Resampling.BICUBIC)


def line(draw, points, fill, width=1):
    draw.line([(x * SCALE, y * SCALE) for x, y in points], fill, width * SCALE, joint="curve")


def polygon(draw, points, fill, outline):
    draw.polygon([(x * SCALE, y * SCALE) for x, y in points], fill, outline, SCALE)


def dot(draw, x, y, radius, fill, outline=None):
    draw.ellipse(
        ((x-radius) * SCALE, (y-radius) * SCALE, (x+radius) * SCALE, (y+radius) * SCALE),
        fill=fill, outline=outline, width=SCALE,
    )


def static_art(title_font):
    image = background()
    draw = ImageDraw.Draw(image, "RGBA")

    for x in range(22, WIDTH, 24):
        line(draw, [(x, 16), (x, 398)], "#7996ba12")
    for y in range(16, HEIGHT, 24):
        line(draw, [(16, y), (1064, y)], "#7996ba12")
    for x in range(442, 1460, 98):
        line(draw, [(808, 209), (x, 415)], "#b0b2fd17")
    for y in (266, 291, 325, 369, 405):
        line(draw, [(500, y), (1078, y)], "#b0b2fd17")

    label_font = font(19, "consola.ttf", "DejaVuSansMono.ttf")
    banner_text = (
        ((51, 164), "Pandurangi", "#c4fae7", title_font),
        ((60, 292), "CORE ELECTRONICS / DIGITAL LOGIC / SIGNALS", "#b5c2d7", label_font),
    )
    for (x, y), text, color, typeface in banner_text:
        draw.text((x * SCALE, y * SCALE), text, fill=color, font=typeface)
    line(draw, [(58, 273), (472, 273)], "#678c9670")
    line(draw, [(58, 273), (143, 273)], "#efb384")
    return image


def draw_first_name(image, frame, title_font):
    alias = 16 <= frame <= 21
    name = "7week" if alias else "Satvik"
    color = "#91f5ce" if alias else "#f1f6ff"
    offset = {15: 3, 16: -5, 21: 4, 22: 3}.get(frame, 0)
    x, y = (51 + offset) * SCALE, 81 * SCALE
    draw = ImageDraw.Draw(image, "RGBA")
    if offset:
        draw.text((x - 5*SCALE, y - SCALE), name, fill="#91f5cebd", font=title_font)
        draw.text((x + 5*SCALE, y + SCALE), name, fill="#f3b47da8", font=title_font)
    draw.text((x, y), name, fill=color, font=title_font)


def spreader_surface():
    size = 320
    surface = Image.new("RGB", (size, size))
    draw = ImageDraw.Draw(surface)
    grain = Random(12)
    for y in range(size):
        highlight = 42 * exp(-((y - size * .38) / (size * .27)) ** 2)
        shade = round(147 + highlight + 18 * y / size) + grain.randint(-3, 3)
        draw.line([(0, y), (size, y)], (shade, shade + 8, shade + 11))
    draw.rounded_rectangle((3, 3, 316, 316), radius=17, outline="#e4e9e9", width=3)
    draw.line([(18, 313), (302, 313)], fill="#728187", width=3)
    draw.ellipse((33, 34, 44, 45), fill="#818d91", outline="#56656b", width=1)
    for y, text, face in (
        (144, "SATVIK", font(28, "consolab.ttf", "DejaVuSansMono-Bold.ttf")),
        (197, "ECE LAB", font(16, "consola.ttf", "DejaVuSansMono.ttf")),
    ):
        draw.text((160, y + 1), text, font=face, anchor="mm", fill="#e3e7e7")
        draw.text((160, y), text, font=face, anchor="mm", fill="#3b474d")
    draw.line([(113, 174), (207, 174)], fill="#7d8b90", width=1)
    alpha = Image.new("L", (size, size))
    ImageDraw.Draw(alpha).rounded_rectangle((0, 0, size-1, size-1), radius=19, fill=255)
    surface.putalpha(alpha)
    return surface


def project_surface(image, texture, origin, right, bottom):
    ox, oy = (value * SCALE for value in origin)
    ux, uy = (value * SCALE for value in (right[0] - origin[0], right[1] - origin[1]))
    vx, vy = (value * SCALE for value in (bottom[0] - origin[0], bottom[1] - origin[1]))
    determinant = ux * vy - uy * vx
    a, b = texture.width * vy / determinant, -texture.width * vx / determinant
    d, e = -texture.height * uy / determinant, texture.height * ux / determinant
    projected = texture.transform(
        image.size, Image.Transform.AFFINE, (a, b, -a * ox - b * oy, d, e, -d * ox - e * oy),
        resample=Image.Resampling.BICUBIC,
    )
    image.paste(projected, (0, 0), projected)


def model(image, phase, metal):
    draw = ImageDraw.Draw(image, "RGBA")
    yaw = -pi / 5 + .18 * sin(phase)
    tilt = .56 + .05 * sin(phase + 1)
    cs, sn = cos(yaw), sin(yaw)

    def project(x, y, z):
        return 803 + x * cs - y * sn, 249 + (x * sn + y * cs) * tilt - z

    def trace(points, z, color, width=1):
        line(draw, [project(x, y, z) for x, y in points], color, width)

    def component(x1, y1, x2, y2, z, fill, border=None):
        points = ((x1, y1), (x2, y1), (x2, y2), (x1, y2))
        polygon(draw, [project(x, y, z) for x, y in points], fill, border)

    def slab(radius, bottom, height, top, copper, teal, edge):
        corners = [(-radius, -radius), (radius, -radius), (radius, radius), (-radius, radius)]
        floor = [project(*point, bottom) for point in corners]
        roof = [project(*point, bottom + height) for point in corners]
        for first, second in ((0, 1), (1, 2), (2, 3), (3, 0)):
            if floor[first][1] + floor[second][1] > 2 * (249 - bottom):
                polygon(draw, [floor[first], floor[second], roof[second], roof[first]],
                        teal if first % 2 else copper, edge)
        polygon(draw, roof, top, edge)

    ring = []
    for index in range(97):
        angle = index * pi / 48
        x, y = 224 * cos(angle), 117 * sin(angle)
        ring.append((804 + .93*x + .36*y, 197 - .36*x + .93*y))
    line(draw, ring, "#9ef5e137")

    slab(142, 0, 9, "#20473c", "#16312c", "#34594b", "#638376")
    traces = (
        ((-133, -84), (-113, -84), (-92, -63), (-42, -63)),
        ((-132, 31), (-117, 31), (-90, 4), (-52, 4)),
        ((-133, 99), (-111, 99), (-87, 75), (-48, 75)),
        ((-65, -130), (-65, -109), (-38, -82), (-38, -50)),
        ((51, -131), (51, -114), (26, -90), (26, -56)),
        ((129, -98), (108, -98), (77, -65), (33, -65)),
        ((131, -29), (111, -29), (85, -4), (44, -4)),
        ((131, 80), (111, 80), (85, 54), (54, 54)),
        ((57, 131), (57, 115), (24, 82), (24, 52)),
        ((-49, 131), (-49, 114), (-18, 83), (-18, 40)),
    )
    for index, points in enumerate(traces):
        color = "#94dfbf" if index in (1, 7) else "#c18d65"
        trace(points, 9, color, 2)
        dot(draw, *project(*points[0], 9), 3.1, "#183339", color)

    for index in (1, 7):
        progress = (phase / (2 * pi) + index / 12) % 1 * 3
        segment = int(progress)
        start, end = traces[index][segment:segment+2]
        position = progress - segment
        x = start[0] + (end[0] - start[0]) * position
        y = start[1] + (end[1] - start[1]) * position
        screen_x, screen_y = project(x, y, 10)
        dot(draw, screen_x, screen_y, 8, "#a2f5d52d")
        dot(draw, screen_x, screen_y, 3.5, "#c3ffea")

    slab(108, 10, 8, "#435c40", "#454a36", "#677351", "#8b986f")
    trace([(-102, -102), (102, -102), (102, 102), (-102, 102), (-102, -102)], 18, "#9ba384")
    for x in (-95, 95):
        for y in (-65, -48, -31, -14, 3, 20, 37, 54, 71):
            component(x - 7, y - 3, x + 7, y + 3, 19, "#c2c9bc", "#626e62")
            component(x - 3.5, y - 3, x + 3.5, y + 3, 20, "#ac895e")
    polygon(draw, [project(x, y, 19) for x, y in ((-99, -99), (-87, -99), (-99, -87))],
            "#e0bd7a", None)

    slab(88, 18, 3, "#30423a", "#23332d", "#21342f", "#67786a")
    slab(85, 21, 6, "#a0abad", "#5a666b", "#828e90", "#bec8c8")
    slab(77, 27, 13, "#bdc7c8", "#637279", "#8e9b9e", "#d4dcdd")
    project_surface(image, metal, project(-77, -77, 40), project(77, -77, 40), project(-77, 77, 40))


def render():
    title_font = font(85, "segoeuib.ttf", "DejaVuSans-Bold.ttf")
    base = static_art(title_font)
    metal = spreader_surface()
    mask = Image.new("L", base.size)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, WIDTH*SCALE-1, HEIGHT*SCALE-1), 24*SCALE, fill=255)
    frames = []
    for index in range(FRAME_COUNT):
        image = base.copy()
        draw_first_name(image, index, title_font)
        model(image, index * 2 * pi / FRAME_COUNT, metal)
        draw = ImageDraw.Draw(image, "RGBA")
        draw.rounded_rectangle((1, 1, WIDTH*SCALE-2, HEIGHT*SCALE-2), 24*SCALE, outline="#73aeaf", width=2)
        # A solid backdrop keeps the GIF clean at the rounded corners.
        image = Image.composite(image, Image.new("RGB", image.size, "#0d1117"), mask)
        frames.append(image.resize((WIDTH, HEIGHT), Image.Resampling.LANCZOS))

    frames[0].save(ASSETS / "ece-header-still.png", optimize=True)
    palette = frames[0].quantize(colors=256)
    reduced = [frame.quantize(palette=palette, dither=Image.Dither.NONE) for frame in frames]
    reduced[0].save(ASSETS / "ece-header.gif", save_all=True, append_images=reduced[1:],
                    duration=100, loop=0, optimize=True)


def render_typing_line():
    phrase = "Core electronics · Circuit simulation · Android development"
    width, height = 900, 64
    face = font(22, "consola.ttf", "DejaVuSansMono.ttf")
    ink = "#b5f3df"
    cursor = "#efb384"
    base = Image.new("RGB", (width * SCALE, height * SCALE), "#0d1117")
    draw = ImageDraw.Draw(base)
    draw.rounded_rectangle((1, 1, width * SCALE - 2, height * SCALE - 2), radius=16 * SCALE,
                           fill="#122329", outline="#41645e", width=SCALE)
    start = round((width * SCALE - face.getlength(phrase) - 29 * SCALE) / 2)
    draw.text((start, 32 * SCALE), ">", fill=cursor, font=face, anchor="lm")
    start += 29 * SCALE

    def frame(text, show_cursor):
        image = base.copy()
        draw = ImageDraw.Draw(image)
        draw.text((start, 32 * SCALE), text, fill=ink, font=face, anchor="lm")
        if show_cursor:
            x = round(start + face.getlength(text) + 4 * SCALE)
            draw.rectangle((x, 23 * SCALE, x + 2 * SCALE, 41 * SCALE), fill=cursor)
        return image.resize((width, height), Image.Resampling.LANCZOS)

    still = frame(phrase, False)
    still.save(ASSETS / "ece-typing-still.png", optimize=True)
    palette = frame(phrase, True).quantize(colors=256)
    frames = [
        frame(phrase[:length], True).quantize(palette=palette, dither=Image.Dither.NONE)
        for length in range(len(phrase) + 1)
    ]
    durations = [360] + [45] * (len(frames) - 2) + [1600]
    frames[0].save(ASSETS / "ece-typing.gif", save_all=True, append_images=frames[1:],
                   duration=durations, loop=0, optimize=True)


if __name__ == "__main__":
    render()
    render_typing_line()
