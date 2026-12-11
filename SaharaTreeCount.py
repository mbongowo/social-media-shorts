from manim import *
import numpy as np
import random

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


class SaharaTreeCount(Scene):
    def construct(self):
        self.camera.background_color = BG
        random.seed(7)

        hook = Text(
            'AN AI COUNTED 1.8 BILLION\nTREES IN THE SAHARA',
            font_size=34,
            color=INK,
            line_spacing=1.2,
            weight=BOLD,
        )
        hook.scale_to_fit_width(config.frame_width * 0.88)
        hook.move_to(UP * 5.7)
        self.add(hook)
        self.wait(1)

        field = Rectangle(width=5.0, height=3.6, color=SAND, stroke_width=2)
        field.move_to(UP * 2.3)
        field_label = Text('satellite photo, 50cm/pixel', font_size=18, color=SAND)
        field_label.next_to(field, DOWN, buff=0.25)

        dots = VGroup(*[
            Dot(
                point=field.get_center() + np.array([
                    random.uniform(-2.3, 2.3),
                    random.uniform(-1.6, 1.6),
                    0,
                ]),
                color=ACCENT,
                radius=0.055,
            )
            for _ in range(70)
        ])

        self.play(Create(field), FadeIn(field_label), run_time=0.7)
        self.play(LaggedStart(*[FadeIn(d) for d in dots], lag_ratio=0.01), run_time=1.1)
        self.wait(0.4)

        scanner = Rectangle(width=1.1, height=1.1, color=WARN, stroke_width=3)
        scanner.move_to(field.get_corner(UL) + np.array([0.6, -0.6, 0]))

        counter = Text('0 trees found', font_size=22, color=WARN, weight=BOLD)
        counter.next_to(field, UP, buff=0.3)

        self.play(FadeIn(scanner), FadeIn(counter), run_time=0.5)

        path_points = [
            field.get_corner(UL) + np.array([0.6, -0.6, 0]),
            field.get_corner(UR) + np.array([-0.6, -0.6, 0]),
            field.get_corner(UR) + np.array([-0.6, -1.8, 0]),
            field.get_corner(UL) + np.array([0.6, -1.8, 0]),
            field.get_corner(UL) + np.array([0.6, -2.8, 0]),
            field.get_corner(UR) + np.array([-0.6, -2.8, 0]),
        ]
        counts = ['12 trees found', '28 trees found', '41 trees found',
                  '55 trees found', '63 trees found', '1.8 billion trees found']

        for point, label in zip(path_points, counts):
            new_counter = Text(label, font_size=22, color=WARN if label != counts[-1] else ACCENT, weight=BOLD)
            new_counter.move_to(counter.get_center())
            self.play(
                scanner.animate.move_to(point),
                Transform(counter, new_counter),
                run_time=0.55,
            )

        self.wait(1.2)

        self.play(FadeOut(scanner), FadeOut(field), FadeOut(dots), FadeOut(field_label))

        big_number = Text('1.8 BILLION', font_size=46, color=ACCENT, weight=BOLD)
        big_number.move_to(UP * 2.1)
        sub = Text('13.4 trees per hectare,\nmost never mapped before', font_size=22, color=INK, line_spacing=1.2)
        sub.move_to(UP * 0.8)
        self.play(FadeIn(big_number, shift=UP * 0.2), FadeIn(sub), run_time=0.9)
        self.wait(1.6)

        self.play(FadeOut(big_number), FadeOut(sub), FadeOut(counter))

        fact = Text(
            'A deep learning model trained on\n'
            '90,000 hand-labeled trees scanned\n'
            'submetre satellite photos across\n'
            '1.3 million km2 of the West African\n'
            'Sahara, Sahel and sub-humid zone,\n'
            'mapping individual tree crowns\n'
            'over 3 m2 each. It found more than\n'
            '1.8 billion trees in land once\n'
            'assumed nearly bare. Brandt, Tucker\n'
            'et al., Nature 587:78-82, 2020,\n'
            'DOI 10.1038/s41586-020-2824-5',
            font_size=17,
            color=INK,
            line_spacing=1.1,
        )
        fact.scale_to_fit_width(config.frame_width * 0.82)
        fact.move_to(DOWN * 3.75)
        self.play(FadeIn(fact, shift=UP * 0.2))
        self.wait(2.8)

        self.play(FadeOut(hook), FadeOut(fact))

        punch = Text(
            'Not empty.\nJust never counted tree by tree.',
            font_size=30,
            color=ACCENT,
            line_spacing=1.2,
            weight=BOLD,
        )
        punch.scale_to_fit_width(config.frame_width * 0.85)
        self.play(FadeIn(punch, shift=UP * 0.2))
        self.wait(1.6)
        self.play(FadeOut(punch))

        endcard(self)
