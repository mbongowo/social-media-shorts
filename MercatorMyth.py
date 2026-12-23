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


class MercatorMyth(Scene):
    def construct(self):
        self.camera.background_color = BG

        hook = Text(
            "Mercator makes Greenland\nlook huge. Does it fool you too?",
            font_size=32,
            color=INK,
            line_spacing=1.2,
        ).scale_to_fit_width(config.frame_width * 0.88)
        hook.to_edge(UP, buff=0.6)
        self.add(hook)
        self.wait(1)

        setup = Text(
            "A popular claim says growing up on\nMercator warps how big you think\ncountries are. Psychologists actually\ntested that claim on real people.",
            font_size=22,
            color=INK,
            line_spacing=1.25,
        ).scale_to_fit_width(config.frame_width * 0.84)
        setup.next_to(hook, DOWN, buff=0.7)
        self.play(FadeIn(setup))
        self.wait(1.5)

        bar_base = Line(LEFT * 2.6, RIGHT * 2.6, color=INK, stroke_width=2)
        bar_m = Rectangle(width=0.8, height=2.5, color=WARN, fill_color=WARN, fill_opacity=0.35, stroke_width=2)
        bar_t = Rectangle(width=0.8, height=1.0, color=ACCENT, fill_color=ACCENT, fill_opacity=0.4, stroke_width=2)
        bar_e = Rectangle(width=0.8, height=1.05, color=SKY, fill_color=SKY, fill_opacity=0.4, stroke_width=2)
        bars = VGroup(bar_m, bar_t, bar_e).arrange(RIGHT, buff=0.7, aligned_edge=DOWN)
        label_m = Text('size on a\nmercator map', font_size=15, color=WARN, line_spacing=1.1).next_to(bar_m, DOWN, buff=0.2)
        label_t = Text('true land\narea', font_size=15, color=ACCENT, line_spacing=1.1).next_to(bar_t, DOWN, buff=0.2)
        label_e = Text('what people\nguessed', font_size=15, color=SKY, line_spacing=1.1).next_to(bar_e, DOWN, buff=0.2)
        chart = VGroup(bars, label_m, label_t, label_e).next_to(setup, DOWN, buff=0.6)
        bar_base.move_to(bars.get_bottom() + DOWN * 0.02)

        self.play(FadeIn(bar_base))
        self.play(LaggedStart(*[Create(b) for b in bars], lag_ratio=0.2))
        self.play(FadeIn(label_m), FadeIn(label_t), FadeIn(label_e))
        self.wait(1.5)

        close_arrow = DoubleArrow(bar_t.get_top() + UP * 0.1, bar_e.get_top() + UP * 0.1, color=ACCENT, buff=0.1, stroke_width=3)
        close_label = Text('nearly matched', font_size=16, color=ACCENT).next_to(close_arrow, UP, buff=0.15)
        self.play(Create(close_arrow), FadeIn(close_label))
        self.wait(1.5)

        self.play(FadeOut(VGroup(chart, bar_base, close_arrow, close_label)))

        fact = Text(
            "Battersby and Montello had people\nestimate the size of 26 world regions.\nTheir guesses tracked real land area,\nnot the inflated size Mercator gives\nregions far from the equator.",
            font_size=22,
            color=INK,
            line_spacing=1.25,
        ).scale_to_fit_width(config.frame_width * 0.86)
        fact.move_to(ORIGIN).shift(UP * 0.4)
        self.play(FadeIn(fact))
        self.wait(2.5)

        citation = Text(
            'Battersby, S.E. and Montello, D.R.,\nAnnals of the AAG, 99(2):273 to 291,\n2009. DOI 10.1080/00045600802683734',
            font_size=16,
            color=SAND,
            line_spacing=1.2,
        ).scale_to_fit_width(config.frame_width * 0.82)
        citation.next_to(fact, DOWN, buff=0.6)
        self.play(FadeIn(citation))
        self.wait(2)

        self.play(FadeOut(fact), FadeOut(citation))

        punch = Text(
            "The map got the size wrong.\nMost people did not.",
            font_size=30,
            color=ACCENT,
            line_spacing=1.25,
        ).scale_to_fit_width(config.frame_width * 0.85)
        punch.move_to(ORIGIN)
        self.play(FadeIn(punch))
        self.wait(2)
        self.play(FadeOut(punch), FadeOut(hook))

        endcard(self)
