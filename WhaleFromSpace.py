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


class WhaleFromSpace(Scene):
    def construct(self):
        self.camera.background_color = BG

        hook = Text(
            "A camera in orbit\njust counted whales.",
            font_size=36,
            color=INK,
            line_spacing=1.2,
        ).scale_to_fit_width(config.frame_width * 0.88)
        hook.to_edge(UP, buff=0.6)
        self.add(hook)
        self.wait(1)

        setup = Text(
            "Whale surveys usually mean renting a\nboat or a plane. Researchers tried\nstacking two small neural networks on\nordinary satellite photos instead.",
            font_size=22,
            color=INK,
            line_spacing=1.25,
        ).scale_to_fit_width(config.frame_width * 0.84)
        setup.next_to(hook, DOWN, buff=0.7)
        self.play(FadeIn(setup))
        self.wait(1.5)

        ocean = Rectangle(
            width=4.6, height=2.0, color=SKY, fill_color=SKY, fill_opacity=0.22, stroke_width=2,
        )
        rng = np.random.default_rng(11)
        xs = rng.uniform(-2.0, 2.0, 6)
        ys = rng.uniform(-0.7, 0.7, 6)
        whales = VGroup(*[
            Ellipse(width=0.34, height=0.14, color=INK, fill_color=INK, fill_opacity=0.9, stroke_width=1)
            .move_to(ocean.get_center() + np.array([x, y, 0]))
            for x, y in zip(xs, ys)
        ])
        boxes = VGroup(*[
            Rectangle(width=0.5, height=0.3, color=ACCENT, stroke_width=2).move_to(w.get_center())
            for w in whales
        ])
        ocean_label = Text('one satellite photo', font_size=16, color=SKY).next_to(ocean, UP, buff=0.2)
        ocean_group = VGroup(ocean_label, ocean, whales).next_to(setup, DOWN, buff=0.55)
        boxes.move_to(ocean.get_center())

        self.play(FadeIn(ocean_label), Create(ocean))
        self.play(LaggedStart(*[FadeIn(w) for w in whales], lag_ratio=0.1))
        self.wait(0.5)
        step1 = Text('step 1: is a whale here at all', font_size=16, color=ACCENT)
        step1.next_to(ocean, DOWN, buff=0.3)
        self.play(FadeIn(step1))
        self.wait(1)
        self.play(FadeOut(step1))
        step2 = Text('step 2: find and count each one', font_size=16, color=ACCENT)
        step2.next_to(ocean, DOWN, buff=0.3)
        self.play(LaggedStart(*[Create(b) for b in boxes], lag_ratio=0.12), FadeIn(step2))
        self.wait(1.5)

        self.play(FadeOut(setup), FadeOut(ocean_label), FadeOut(ocean), FadeOut(whales), FadeOut(boxes), FadeOut(step2))

        bar_base = Line(LEFT * 2.2, RIGHT * 2.2, color=INK, stroke_width=2)
        bar1 = Rectangle(width=0.9, height=1.3, color=WARN, fill_color=WARN, fill_opacity=0.35, stroke_width=2)
        bar2 = Rectangle(width=0.9, height=1.95, color=ACCENT, fill_color=ACCENT, fill_opacity=0.4, stroke_width=2)
        bars = VGroup(bar1, bar2).arrange(RIGHT, buff=1.0, aligned_edge=DOWN)
        label1 = Text('one network alone', font_size=16, color=WARN).next_to(bar1, DOWN, buff=0.2)
        label2 = Text('two networks in a row', font_size=16, color=ACCENT).next_to(bar2, DOWN, buff=0.2)
        plus = Text('+36%', font_size=22, color=ACCENT).next_to(bar2, UP, buff=0.2)
        bar_group = VGroup(bars, label1, label2, plus).move_to(ORIGIN).shift(UP * 0.2)

        self.play(FadeIn(bars), FadeIn(label1), FadeIn(label2))
        self.wait(0.5)
        self.play(FadeIn(plus))
        self.wait(1.5)

        self.play(FadeOut(bar_group))

        fact = Text(
            "On Google Earth images from ten\nwhale hotspots, the two-step system\nhit 94% F1 counting whales, a 36%\njump over one network alone.",
            font_size=22,
            color=INK,
            line_spacing=1.25,
        ).scale_to_fit_width(config.frame_width * 0.86)
        fact.move_to(ORIGIN).shift(UP * 0.4)
        self.play(FadeIn(fact))
        self.wait(2.5)

        citation = Text(
            'Guirado, Tabik, Rivas, Alcaraz-Segura\n& Herrera, Sci Rep 9:14259, 2019.\nDOI 10.1038/s41598-019-50795-9',
            font_size=16,
            color=SAND,
            line_spacing=1.2,
        ).scale_to_fit_width(config.frame_width * 0.82)
        citation.next_to(fact, DOWN, buff=0.6)
        self.play(FadeIn(citation))
        self.wait(2)

        self.play(FadeOut(fact), FadeOut(citation))

        punch = Text(
            "The ocean did not need a boat.\nIt needed a second look.",
            font_size=30,
            color=ACCENT,
            line_spacing=1.25,
        ).scale_to_fit_width(config.frame_width * 0.85)
        punch.move_to(ORIGIN)
        self.play(FadeIn(punch))
        self.wait(2)
        self.play(FadeOut(punch), FadeOut(hook))

        endcard(self)
