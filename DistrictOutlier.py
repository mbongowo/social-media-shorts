from manim import *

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
    brand = Text('Maps, satellites & GeoAI', font_size=28, color=INK)
    line = Line(LEFT * 2.2, RIGHT * 2.2, color=ACCENT, stroke_width=4)
    follow = Text('Follow for more', font_size=24, color=ACCENT)
    group = VGroup(brand, line, follow).arrange(DOWN, buff=0.35)
    scene.play(FadeIn(group))
    scene.wait(1.5)
    scene.play(FadeOut(group))


class DistrictOutlier(Scene):
    def construct(self):
        self.camera.background_color = BG

        hook = Text(
            "A district's shape can prove\na map was rigged.",
            font_size=36,
            color=INK,
            line_spacing=1.2,
        ).scale_to_fit_width(config.frame_width * 0.88)
        hook.to_edge(UP, buff=0.6)
        self.add(hook)
        self.wait(1)

        setup = Text(
            "Redraw the district lines thousands of\ntimes, keeping every map legal and\nas compact as the real one.",
            font_size=23,
            color=INK,
            line_spacing=1.25,
        ).scale_to_fit_width(config.frame_width * 0.84)
        setup.next_to(hook, DOWN, buff=0.7)
        self.play(FadeIn(setup))
        self.wait(1.5)

        real_shape = Polygon(
            [-1.1, 0.3, 0], [-0.3, 0.9, 0], [0.6, 0.7, 0], [1.0, 0.0, 0],
            [0.5, -0.7, 0], [-0.4, -0.8, 0], [-1.2, -0.3, 0],
            color=WARN, fill_color=WARN, fill_opacity=0.35, stroke_width=3,
        ).scale(0.55)
        real_label = Text('enacted map', font_size=18, color=WARN)
        real_group = VGroup(real_shape, real_label).arrange(DOWN, buff=0.18)
        real_group.next_to(setup, DOWN, buff=0.6)
        self.play(FadeIn(real_group))
        self.wait(1)

        alt_shapes = VGroup(*[
            RegularPolygon(n=6, color=ACCENT, fill_color=ACCENT, fill_opacity=0.25, stroke_width=2).scale(0.3)
            for _ in range(5)
        ]).arrange(RIGHT, buff=0.25)
        alt_label = Text('legal alternatives, redrawn by computer', font_size=16, color=ACCENT)
        alt_group = VGroup(alt_shapes, alt_label).arrange(DOWN, buff=0.22)
        alt_group.next_to(real_group, DOWN, buff=0.55)
        self.play(LaggedStart(*[FadeIn(s) for s in alt_shapes], lag_ratio=0.15))
        self.play(FadeIn(alt_label))
        self.wait(1.5)

        self.play(FadeOut(setup), FadeOut(real_group), FadeOut(alt_group))

        axis = Line(LEFT * 2.6, RIGHT * 2.6, color=INK, stroke_width=2)
        axis_label = Text('how skewed the map is', font_size=16, color=INK)
        axis_label.next_to(axis, DOWN, buff=0.25)
        green_dots = VGroup(*[
            Dot(point=axis.get_start() + RIGHT * x, radius=0.05, color=ACCENT)
            for x in np.random.default_rng(7).uniform(0.1, 2.6, 15)
        ])
        red_dot = Dot(point=axis.get_end() + LEFT * 0.05, radius=0.09, color=WARN)
        red_label = Text('actual map', font_size=16, color=WARN).next_to(red_dot, UP, buff=0.2)
        dot_group = VGroup(axis, axis_label, green_dots, red_dot, red_label)
        dot_group.move_to(ORIGIN).shift(UP * 0.3)

        self.play(Create(axis), FadeIn(axis_label))
        self.play(LaggedStart(*[FadeIn(d) for d in green_dots], lag_ratio=0.05))
        self.wait(0.5)
        self.play(FadeIn(red_dot), FadeIn(red_label))
        self.wait(1.5)

        self.play(FadeOut(dot_group))

        fact = Text(
            "Pennsylvania's 2011 map was checked\nagainst that whole range of legal\nalternatives. Among all of them, only\n1 in 100,000 was just as skewed.",
            font_size=22,
            color=INK,
            line_spacing=1.25,
        ).scale_to_fit_width(config.frame_width * 0.86)
        fact.move_to(ORIGIN).shift(UP * 0.4)
        self.play(FadeIn(fact))
        self.wait(2.5)

        citation = Text(
            'Chikina, Frieze & Pegden, PNAS\n114(11):2860-2865, 2017.\nDOI 10.1073/pnas.1617540114',
            font_size=16,
            color=SAND,
            line_spacing=1.2,
        ).scale_to_fit_width(config.frame_width * 0.82)
        citation.next_to(fact, DOWN, buff=0.6)
        self.play(FadeIn(citation))
        self.wait(2)

        self.play(FadeOut(fact), FadeOut(citation))

        punch = Text(
            "The map did not need an opinion.\nIt needed a p-value.",
            font_size=30,
            color=ACCENT,
            line_spacing=1.25,
        ).scale_to_fit_width(config.frame_width * 0.85)
        punch.move_to(ORIGIN)
        self.play(FadeIn(punch))
        self.wait(2)
        self.play(FadeOut(punch), FadeOut(hook))

        endcard(self)
