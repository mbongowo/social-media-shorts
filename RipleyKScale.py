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


class RipleyKScale(Scene):
    def construct(self):
        self.camera.background_color = BG

        hook = Text(
            'ONE MAP OF DOTS,\nTWO OPPOSITE VERDICTS',
            font_size=36,
            color=INK,
            line_spacing=1.2,
            weight=BOLD,
        )
        hook.scale_to_fit_width(config.frame_width * 0.88)
        hook.move_to(UP * 5.7)
        self.add(hook)
        self.wait(1)

        boundary = Rectangle(width=4.6, height=3.6, color=INK, stroke_width=2)
        boundary.move_to(UP * 2.4)

        cluster_a = VGroup(*[
            Dot(point=boundary.get_center() + LEFT * 1.3 + np.array([dx, dy, 0]), color=SKY, radius=0.07)
            for dx, dy in [(-0.2, 0.2), (0.1, 0.3), (0.25, -0.1), (-0.1, -0.25), (0.0, 0.0)]
        ])
        cluster_b = VGroup(*[
            Dot(point=boundary.get_center() + RIGHT * 1.3 + np.array([dx, dy, 0]), color=SKY, radius=0.07)
            for dx, dy in [(-0.2, -0.2), (0.15, 0.25), (0.2, -0.05), (-0.15, 0.1), (0.0, 0.0)]
        ])
        center_dot = cluster_a[4]

        self.play(FadeIn(boundary), run_time=0.6)
        self.play(FadeIn(cluster_a), FadeIn(cluster_b), run_time=0.8)
        self.wait(0.6)

        small_circle = Circle(radius=0.45, color=ACCENT, stroke_width=3).move_to(center_dot.get_center())
        small_label = Text('small r: CLUSTERED', font_size=20, color=ACCENT)
        small_label.next_to(boundary, DOWN, buff=0.3)
        self.play(Create(small_circle), FadeIn(small_label), run_time=0.8)
        self.wait(1.1)

        big_circle = Circle(radius=2.6, color=WARN, stroke_width=3).move_to(center_dot.get_center())
        big_label = Text('large r: SPREAD OUT', font_size=20, color=WARN)
        big_label.next_to(boundary, DOWN, buff=0.3)
        self.play(
            Transform(small_circle, big_circle),
            FadeOut(small_label),
            FadeIn(big_label),
            run_time=1.0,
        )
        self.wait(1.2)

        self.play(
            FadeOut(boundary), FadeOut(cluster_a), FadeOut(cluster_b),
            FadeOut(small_circle), FadeOut(big_label),
        )

        axes = Axes(
            x_range=[0, 2, 0.5],
            y_range=[0, 14, 2],
            x_length=4.6,
            y_length=3.4,
            axis_config={'color': INK, 'stroke_width': 2, 'include_tip': False},
        )
        axes.move_to(UP * 2.3)

        baseline = axes.plot(lambda x: np.pi * x ** 2, color=INK, stroke_width=3)
        baseline_dashed = DashedVMobject(baseline, num_dashes=24)
        observed = axes.plot(lambda x: np.pi * x ** 2 * (1.5 - 0.35 * x), color=ACCENT, stroke_width=4)

        base_label = Text('random baseline: K(r)=pi r^2', font_size=18, color=INK)
        base_label.next_to(axes, UP, buff=0.2)
        obs_label = Text("this map's own K(r)", font_size=18, color=ACCENT)
        obs_label.next_to(base_label, DOWN, buff=0.18)

        self.play(Create(axes), run_time=0.7)
        self.play(Create(baseline_dashed), FadeIn(base_label), run_time=0.9)
        self.wait(0.4)
        self.play(Create(observed), FadeIn(obs_label), run_time=1.0)
        self.wait(1.4)

        self.play(
            FadeOut(axes), FadeOut(baseline_dashed), FadeOut(observed),
            FadeOut(base_label), FadeOut(obs_label),
        )

        fact = Text(
            "Ripley's K function checks\nclustering at every distance r\nat once. Under pure randomness\nit has one exact answer:\nK(r) = pi * r^2. Points above\nthat curve cluster at r; below\nit, they spread out, often both\nin the same map. Ripley, B.D.,\nJ. Appl. Probability, 13:255-266,\n1976, DOI 10.2307/3212829",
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
            'Same dots, different verdict,\njust by changing how far you look.',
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
