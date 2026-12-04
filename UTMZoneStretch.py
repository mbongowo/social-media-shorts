from manim import *
import numpy as np

config.frame_width = 8.0
config.frame_height = 14.22

INK = '#eaf2ef'
ACCENT = '#39d98a'
WARN = '#ff6b6b'
SKY = '#4aa8ff'
SAND = '#e8c268'
BG = '#0b1c17'

config.background_color = BG


def endcard(scene):
    brand = Text('Maps, satellites & GeoAI', font_size=34, color=INK)
    line = Line(LEFT * 2.2, RIGHT * 2.2, color=ACCENT, stroke_width=5)
    follow = Text('Follow for more', font_size=30, color=SAND)
    group = VGroup(brand, line, follow).arrange(DOWN, buff=0.45)
    scene.play(FadeIn(group, shift=UP * 0.3))
    scene.wait(1.4)


class UTMZoneStretch(Scene):
    def construct(self):
        self.camera.background_color = BG

        hook = Text(
            'The grid on your map\nalready lies a little',
            font_size=37,
            color=INK,
            line_spacing=1.2,
            weight=BOLD,
        )
        hook.scale_to_fit_width(config.frame_width * 0.88)
        hook.move_to(UP * 5.7)
        self.add(hook)
        self.wait(1)

        zone = Rectangle(width=2.6, height=4.6, color=INK, stroke_width=2)
        zone.move_to(UP * 2.0)

        center_line = Line(zone.get_top(), zone.get_bottom(), color=ACCENT, stroke_width=4)
        center_line.move_to(zone.get_center())

        edge_x = zone.get_right()[0]
        edge_line = Line(
            np.array([edge_x, zone.get_top()[1], 0.0]),
            np.array([edge_x, zone.get_bottom()[1], 0.0]),
            color=WARN,
            stroke_width=4,
        )

        center_label = Text('0.9996', font_size=22, color=ACCENT)
        center_label.next_to(center_line, LEFT, buff=0.2)
        edge_label = Text('1.0010', font_size=22, color=WARN)
        edge_label.next_to(edge_line, RIGHT, buff=0.2)

        zone_caption = Text('one UTM zone, 6 deg wide', font_size=20, color=SAND)
        zone_caption.next_to(zone, UP, buff=0.3)

        self.play(Create(zone), FadeIn(zone_caption), run_time=0.9)
        self.play(Create(center_line), FadeIn(center_label), run_time=0.7)
        self.play(Create(edge_line), FadeIn(edge_label), run_time=0.7)
        self.wait(1.0)

        self.play(
            FadeOut(zone), FadeOut(zone_caption),
            FadeOut(center_line), FadeOut(center_label),
            FadeOut(edge_line), FadeOut(edge_label),
        )

        true_bar = Line(LEFT * 2.6, RIGHT * 2.6, color=INK, stroke_width=6)
        true_bar.move_to(UP * 2.6)
        true_label = Text('true ground: 10 km', font_size=22, color=INK)
        true_label.next_to(true_bar, UP, buff=0.25)

        grid_bar = Line(LEFT * 2.6, RIGHT * 2.626, color=WARN, stroke_width=6)
        grid_bar.move_to(UP * 1.1)
        grid_label = Text('grid near zone edge: 10.01 km', font_size=22, color=WARN)
        grid_label.next_to(grid_bar, UP, buff=0.25)

        self.play(Create(true_bar), FadeIn(true_label), run_time=0.8)
        self.wait(0.4)
        self.play(Create(grid_bar), FadeIn(grid_label), run_time=0.8)
        self.wait(1.2)

        self.play(
            FadeOut(true_bar), FadeOut(true_label),
            FadeOut(grid_bar), FadeOut(grid_label),
        )

        fact = Text(
            'UTM zones scale ground distance\nby 0.9996 to 1.0010 to fit a flat\ngrid. Near a zone equator edge,\na true 10 km line reads about\n10 m long on the grid.\nSnyder, USGS Professional Paper\n1395, 1987, DOI 10.3133/pp1395',
            font_size=24,
            color=INK,
            line_spacing=1.2,
        )
        fact.scale_to_fit_width(config.frame_width * 0.86)
        fact.move_to(DOWN * 4.4)
        self.play(FadeIn(fact, shift=UP * 0.2))
        self.wait(2.4)

        self.play(FadeOut(hook), FadeOut(fact))

        punch = Text(
            'Straight lines do not\nsurvive flattening.',
            font_size=34,
            color=ACCENT,
            line_spacing=1.2,
            weight=BOLD,
        )
        punch.scale_to_fit_width(config.frame_width * 0.85)
        self.play(FadeIn(punch, shift=UP * 0.2))
        self.wait(1.5)
        self.play(FadeOut(punch))

        endcard(self)
