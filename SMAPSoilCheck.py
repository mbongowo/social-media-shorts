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


class SMAPSoilCheck(Scene):
    def construct(self):
        self.camera.background_color = BG

        hook = Text(
            'A satellite can feel\nhow wet your soil is',
            font_size=37,
            color=INK,
            line_spacing=1.2,
            weight=BOLD,
        )
        hook.scale_to_fit_width(config.frame_width * 0.88)
        hook.move_to(UP * 5.7)
        self.add(hook)
        self.wait(1)

        ground = Rectangle(width=4.4, height=1.4, color=SAND, fill_color=SAND, fill_opacity=0.25, stroke_width=2)
        ground.move_to(UP * 1.0)
        ground_label = Text('soil, top 5 cm', font_size=20, color=SAND)
        ground_label.next_to(ground, DOWN, buff=0.25)

        sat_body = Square(side_length=0.5, color=INK, fill_color=INK, fill_opacity=0.9)
        sat_wing_l = Line(LEFT * 0.6, LEFT * 0.25, color=SKY, stroke_width=5)
        sat_wing_r = Line(RIGHT * 0.25, RIGHT * 0.6, color=SKY, stroke_width=5)
        satellite = VGroup(sat_wing_l, sat_body, sat_wing_r)
        satellite.move_to(UP * 4.0)
        sat_label = Text('SMAP, 685 km up', font_size=20, color=SKY)
        sat_label.next_to(satellite, RIGHT, buff=0.3)

        sightline = DashedLine(satellite.get_bottom(), ground.get_top(), color=INK, stroke_width=2)

        arc1 = Arc(radius=0.4, start_angle=PI * 0.8, angle=-PI * 0.6, color=ACCENT, stroke_width=3)
        arc2 = Arc(radius=0.7, start_angle=PI * 0.8, angle=-PI * 0.6, color=ACCENT, stroke_width=3)
        arcs = VGroup(arc1, arc2)
        arcs.move_to(satellite.get_center() + DOWN * 0.9)

        self.play(FadeIn(ground), FadeIn(ground_label), run_time=0.8)
        self.play(FadeIn(satellite), FadeIn(sat_label), run_time=0.7)
        self.play(Create(sightline), run_time=0.6)
        self.play(FadeIn(arcs), run_time=0.6)
        self.wait(1.2)

        self.play(
            FadeOut(ground), FadeOut(ground_label),
            FadeOut(satellite), FadeOut(sat_label),
            FadeOut(sightline), FadeOut(arcs),
        )

        target_bar = Line(LEFT * 2.0, RIGHT * 2.0, color=WARN, stroke_width=6)
        target_bar.move_to(UP * 2.6)
        target_label = Text('mission target: 0.040', font_size=22, color=WARN)
        target_label.next_to(target_bar, UP, buff=0.25)

        achieved_bar = Line(LEFT * 1.9, RIGHT * 1.9, color=ACCENT, stroke_width=6)
        achieved_bar.move_to(UP * 1.1)
        achieved_label = Text('SMAP achieved: 0.038', font_size=22, color=ACCENT)
        achieved_label.next_to(achieved_bar, UP, buff=0.25)

        self.play(Create(target_bar), FadeIn(target_label), run_time=0.8)
        self.wait(0.4)
        self.play(Create(achieved_bar), FadeIn(achieved_label), run_time=0.8)
        self.wait(1.2)

        self.play(
            FadeOut(target_bar), FadeOut(target_label),
            FadeOut(achieved_bar), FadeOut(achieved_label),
        )

        fact = Text(
            'SMAP reads soil moisture from\n685 km up, no probe in the\nground. It matches field truth\nto within 0.038 m3/m3, every\n2 to 3 days, worldwide. Chan\net al., IEEE TGRS, 2016, DOI\n10.1109/TGRS.2016.2561938',
            font_size=21,
            color=INK,
            line_spacing=1.15,
        )
        fact.scale_to_fit_width(config.frame_width * 0.84)
        fact.move_to(DOWN * 4.0)
        self.play(FadeIn(fact, shift=UP * 0.2))
        self.wait(2.6)

        self.play(FadeOut(hook), FadeOut(fact))

        punch = Text(
            'No boots in the mud.\nJust a radio from orbit.',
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
