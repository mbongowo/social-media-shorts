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


class PoleOfInaccessibility(Scene):
    def construct(self):
        self.camera.background_color = BG

        hook = Text(
            'THE FARTHEST POINT FROM ANY\nOCEAN WAS MISPLACED FOR DECADES',
            font_size=32,
            color=INK,
            line_spacing=1.2,
            weight=BOLD,
        )
        hook.scale_to_fit_width(config.frame_width * 0.88)
        hook.move_to(UP * 5.7)
        self.add(hook)
        self.wait(1)

        land = Ellipse(width=5.6, height=3.4, color=SAND, stroke_width=3)
        land.move_to(UP * 2.0)
        land_label = Text('Eurasia, simplified', font_size=18, color=SAND)
        land_label.next_to(land, DOWN, buff=0.22)
        self.play(Create(land), FadeIn(land_label), run_time=0.8)

        old_point = land.get_center() + np.array([0.15, 0.15, 0])
        old_dot = Dot(old_point, color=WARN, radius=0.09)
        old_x = Text('X', font_size=20, color=WARN, weight=BOLD).move_to(old_point)
        old_label = Text('old map: 2,645 km from sea', font_size=18, color=WARN)
        old_label.next_to(land, UP, buff=0.25)
        self.play(FadeIn(old_dot), FadeIn(old_x), FadeIn(old_label), run_time=0.6)
        self.wait(0.5)

        ob_inlet = Line(
            land.get_top() + np.array([-0.3, 0, 0]),
            land.get_top() + np.array([-0.1, 1.0, 0]),
            color=SKY, stroke_width=6,
        )
        ob_label = Text('Gulf of Ob: left off old maps', font_size=17, color=SKY)
        ob_label.next_to(ob_inlet, RIGHT, buff=0.2).shift(UP * 0.2)
        self.play(Create(ob_inlet), FadeIn(ob_label), run_time=0.8)
        self.wait(0.6)

        new_point = land.get_center() + np.array([-0.55, -0.3, 0])
        new_dot = Dot(new_point, color=ACCENT, radius=0.1)
        new_label = Text('2007 recalculation: 2,510 km', font_size=18, color=ACCENT, weight=BOLD)
        new_label.next_to(land, UP, buff=0.25)

        self.play(
            FadeOut(old_x), FadeOut(old_label),
            Transform(old_dot, new_dot),
            FadeIn(new_label),
            run_time=0.9,
        )
        self.wait(1.1)

        arrow1 = Arrow(new_point, new_point + np.array([-1.6, -1.4, 0]), color=SKY, stroke_width=3, buff=0)
        arrow2 = Arrow(new_point, new_point + np.array([1.7, -1.3, 0]), color=SKY, stroke_width=3, buff=0)
        arrow3 = Arrow(new_point, new_point + np.array([-0.1, 1.5, 0]), color=SKY, stroke_width=3, buff=0)
        self.play(Create(arrow1), Create(arrow2), Create(arrow3), run_time=0.7)
        self.wait(1.2)

        self.play(
            FadeOut(land), FadeOut(land_label), FadeOut(old_dot), FadeOut(new_label),
            FadeOut(ob_inlet), FadeOut(ob_label), FadeOut(arrow1), FadeOut(arrow2), FadeOut(arrow3),
        )

        big_number = Text('120 KM OFF', font_size=46, color=ACCENT, weight=BOLD)
        big_number.move_to(UP * 2.1)
        sub = Text('one uncounted gulf moved the\nmost landlocked point on Earth', font_size=22, color=INK, line_spacing=1.2)
        sub.move_to(UP * 0.5)
        self.play(FadeIn(big_number, shift=UP * 0.2), FadeIn(sub), run_time=0.9)
        self.wait(1.6)

        self.play(FadeOut(big_number), FadeOut(sub))

        fact = Text(
            'The Eurasian pole of inaccessibility,\n'
            'the point farthest from any coast,\n'
            'was long cited at 2,645 km from the\n'
            'sea. A 2007 recalculation that counted\n'
            'the Gulf of Ob as ocean found the true\n'
            'figure is 2,510 km, a correction of\n'
            '156 to 435 km from earlier estimates.\n'
            'Garcia-Castellanos and Lombardo,\n'
            'Scottish Geographical Journal,\n'
            '123(3):227-233, 2007,\n'
            'DOI 10.1080/14702540801897809',
            font_size=16,
            color=INK,
            line_spacing=1.1,
        )
        fact.scale_to_fit_width(config.frame_width * 0.82)
        fact.move_to(DOWN * 3.75)
        self.play(FadeIn(fact, shift=UP * 0.2))
        self.wait(2.9)

        self.play(FadeOut(hook), FadeOut(fact))

        punch = Text(
            'Even "the middle of nowhere"\nneeded a recount.',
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
