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


class TanDEMXAccuracy(Scene):
    def construct(self):
        self.camera.background_color = BG

        hook = Text(
            "Two satellites measured\nEarth's height, everywhere.",
            font_size=38,
            color=INK,
            line_spacing=1.2,
        ).scale_to_fit_width(config.frame_width * 0.88)
        hook.to_edge(UP, buff=0.6)
        self.add(hook)
        self.wait(1)

        setup = Text(
            "TanDEM-X flies a few hundred meters\nfrom TerraSAR-X, same radar echo,\ntwo positions at once.",
            font_size=24,
            color=INK,
            line_spacing=1.25,
        ).scale_to_fit_width(config.frame_width * 0.82)
        setup.next_to(hook, DOWN, buff=0.8)
        self.play(FadeIn(setup))
        self.wait(1.5)

        sat_a = Dot(point=LEFT * 1.1 + UP * 1.0, radius=0.09, color=SKY)
        sat_b = Dot(point=RIGHT * 1.1 + UP * 1.0, radius=0.09, color=ACCENT)
        label_a = Text('TerraSAR-X', font_size=18, color=SKY).next_to(sat_a, UP, buff=0.12)
        label_b = Text('TanDEM-X', font_size=18, color=ACCENT).next_to(sat_b, UP, buff=0.12)
        baseline = DashedLine(sat_a.get_center(), sat_b.get_center(), color=SAND, stroke_width=2)

        ground = Line(LEFT * 2.6 + DOWN * 1.6, RIGHT * 2.6 + DOWN * 1.6, color=INK, stroke_width=3)
        target = Dot(point=DOWN * 1.6, radius=0.07, color=WARN)
        echo_a = DashedLine(sat_a.get_center(), target.get_center(), color=SKY, stroke_width=2)
        echo_b = DashedLine(sat_b.get_center(), target.get_center(), color=ACCENT, stroke_width=2)

        diagram = VGroup(ground, sat_a, sat_b, label_a, label_b, baseline, target, echo_a, echo_b)
        diagram.next_to(setup, DOWN, buff=0.7)

        self.play(
            FadeIn(sat_a), FadeIn(sat_b), FadeIn(label_a), FadeIn(label_b),
            Create(baseline),
        )
        self.wait(0.5)
        self.play(Create(ground), FadeIn(target))
        self.play(Create(echo_a), Create(echo_b))
        self.wait(1.5)

        self.play(FadeOut(setup), FadeOut(diagram))

        fact = Text(
            "Mission spec: under 10 m error, 90% of\nthe time. Checked against 3 million GPS\npoints worldwide, it hit under 2 m,\n5x better than required.",
            font_size=23,
            color=INK,
            line_spacing=1.25,
        ).scale_to_fit_width(config.frame_width * 0.86)
        fact.move_to(ORIGIN)
        self.play(FadeIn(fact))
        self.wait(2.5)

        spec_bar = Rectangle(width=1.0, height=2.2, color=WARN, fill_color=WARN, fill_opacity=0.85)
        achieved_bar = Rectangle(width=1.0, height=0.44, color=ACCENT, fill_color=ACCENT, fill_opacity=0.85)
        bars = VGroup(spec_bar, achieved_bar).arrange(RIGHT, buff=1.2, aligned_edge=DOWN)
        spec_label = Text('10 m required', font_size=18, color=WARN).next_to(spec_bar, UP, buff=0.12)
        achieved_label = Text('<2 m achieved', font_size=18, color=ACCENT).next_to(achieved_bar, UP, buff=0.12)
        bar_group = VGroup(bars, spec_label, achieved_label)
        bar_group.next_to(fact, DOWN, buff=0.8)

        self.play(FadeIn(bars), FadeIn(spec_label), FadeIn(achieved_label))
        self.wait(2)

        citation = Text(
            'Wessel et al., ISPRS Journal of Photogrammetry\nand Remote Sensing, 139:171-182, 2018.\nDOI 10.1016/j.isprsjprs.2018.02.017',
            font_size=16,
            color=SAND,
            line_spacing=1.2,
        ).scale_to_fit_width(config.frame_width * 0.86)
        citation.next_to(bar_group, DOWN, buff=0.6)
        self.play(FadeIn(citation))
        self.wait(2)

        self.play(FadeOut(fact), FadeOut(bar_group), FadeOut(citation))

        punch = Text(
            "One satellite guesses height.\nTwo, flying together, measure it.",
            font_size=30,
            color=ACCENT,
            line_spacing=1.25,
        ).scale_to_fit_width(config.frame_width * 0.85)
        punch.move_to(ORIGIN)
        self.play(FadeIn(punch))
        self.wait(2)
        self.play(FadeOut(punch), FadeOut(hook))

        endcard(self)
