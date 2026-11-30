from manim import *

config.frame_width = 8.0
config.frame_height = 14.22

INK = '#eaf2ef'
ACCENT = '#39d98a'
WARN = '#ff6b6b'
SKY = '#4aa8ff'
SAND = '#e8c268'
BG = '#0b1c17'


def endcard(scene):
    title = Text("Maps, satellites & GeoAI", font_size=34, color=INK)
    title.scale_to_fit_width(config.frame_width * 0.82)
    line = Line(LEFT * 2.2, RIGHT * 2.2, color=ACCENT)
    follow = Text("Follow for more", font_size=30, color=ACCENT)
    follow.scale_to_fit_width(config.frame_width * 0.6)
    group = VGroup(title, line, follow).arrange(DOWN, buff=0.4)
    scene.add(group)
    scene.wait(1.4)


class ClusterOrChance(Scene):
    def construct(self):
        self.camera.background_color = BG

        hook = Text(
            "A 'CLUSTER' ON A MAP\nCAN BE PURE CHANCE",
            font_size=40,
            color=INK,
            line_spacing=1.1,
        )
        hook.scale_to_fit_width(config.frame_width * 0.86)
        hook.to_edge(UP, buff=0.9)
        self.add(hook)
        self.wait(1)

        setup = Text(
            "A scan statistic slides circles of\nevery size across the whole map.",
            font_size=27,
            color=SAND,
            line_spacing=1.1,
        )
        setup.scale_to_fit_width(config.frame_width * 0.82)
        setup.next_to(hook, DOWN, buff=0.7)
        self.play(FadeIn(setup))
        self.wait(1.3)
        self.play(FadeOut(setup))

        frame = Square(side_length=3.6, color=INK, stroke_width=2)
        frame.move_to(UP * 0.2)

        import random
        random.seed(7)
        dots = VGroup()
        for _ in range(26):
            x = random.uniform(-1.6, 1.6)
            y = random.uniform(-1.6, 1.6)
            dots.add(Dot(frame.get_center() + np.array([x, y, 0]), radius=0.045, color=INK))
        for _ in range(7):
            x = random.uniform(-0.5, 0.9)
            y = random.uniform(-0.3, 1.1)
            dots.add(Dot(frame.get_center() + np.array([x, y, 0]), radius=0.045, color=INK))

        scanner = Circle(radius=0.55, color=SKY, stroke_width=3)
        scanner.move_to(frame.get_center() + LEFT * 1.3 + DOWN * 1.1)

        self.play(Create(frame), FadeIn(dots))
        self.play(Create(scanner))

        positions = [
            frame.get_center() + LEFT * 1.3 + DOWN * 1.1,
            frame.get_center() + RIGHT * 1.2 + DOWN * 0.8,
            frame.get_center() + RIGHT * 0.9 + UP * 1.0,
            frame.get_center() + LEFT * 0.8 + UP * 1.0,
            frame.get_center() + RIGHT * 0.2 + UP * 0.4,
        ]
        for pos in positions[1:]:
            self.play(scanner.animate.move_to(pos), run_time=0.45)
        self.wait(0.2)

        self.play(scanner.animate.set_color(WARN).scale(1.05), run_time=0.5)
        cluster_dots = VGroup(*[d for d in dots if np.linalg.norm(d.get_center() - scanner.get_center()) < 0.9])
        self.play(cluster_dots.animate.set_color(WARN))
        winner_label = Text("MOST LIKELY CLUSTER", font_size=22, color=WARN)
        winner_label.scale_to_fit_width(config.frame_width * 0.7)
        winner_label.next_to(frame, DOWN, buff=0.35)
        self.play(FadeIn(winner_label))
        self.wait(1.2)
        self.play(FadeOut(VGroup(frame, dots, scanner, winner_label)))

        badge = Text("1 in 1,000", font_size=34, color=ACCENT)
        badge.scale_to_fit_width(config.frame_width * 0.6)
        badge.move_to(ORIGIN)
        self.play(FadeIn(badge))
        self.wait(1.3)
        self.play(FadeOut(badge))

        fact = Text(
            "That winning circle is tested against\n999 randomly reshuffled versions\nof the same map. It only counts as\na real cluster if it beats all 999,\na p-value of 0.001.\n(Kulldorff, Communications in\nStatistics, 1997)",
            font_size=25,
            color=INK,
            line_spacing=1.15,
        )
        fact.scale_to_fit_width(config.frame_width * 0.86)
        fact.move_to(DOWN * 3.9)
        self.play(FadeIn(fact))
        self.wait(3.4)
        self.play(FadeOut(fact))

        punch = Text("Not every blob is an outbreak.\nMath decides which one is.", font_size=34, color=ACCENT, line_spacing=1.1)
        punch.scale_to_fit_width(config.frame_width * 0.84)
        punch.move_to(ORIGIN)
        self.play(FadeIn(punch))
        self.wait(1.6)
        self.play(FadeOut(punch))

        endcard(self)
