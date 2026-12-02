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
    brand = Text('Maps, satellites & GeoAI', font='sans-serif', color=INK, font_size=40)
    brand.scale_to_fit_width(config.frame_width * 0.82)
    line = Line(LEFT * 2.2, RIGHT * 2.2, color=ACCENT, stroke_width=6)
    follow = Text('Follow for more', font='sans-serif', color=ACCENT, font_size=34)
    follow.scale_to_fit_width(config.frame_width * 0.6)
    group = VGroup(brand, line, follow).arrange(DOWN, buff=0.5)
    scene.add(group)
    scene.wait(2)


class UngaugedFlood(Scene):
    def construct(self):
        self.camera.background_color = BG

        hook = Text(
            "This river has zero\nflood sensors on it.",
            font='sans-serif', color=INK, font_size=56, line_spacing=1.1,
        )
        hook.scale_to_fit_width(config.frame_width * 0.86)
        hook.to_edge(UP, buff=0.9)

        self.add(hook)
        self.wait(1)

        # Visual: a world map strip of small "gauge" dots feeding a neural net
        # funnel, pointed at one dot with a question mark (the ungauged river).
        world_band = RoundedRectangle(
            corner_radius=0.15, width=6.6, height=2.6, color=INK, stroke_width=2
        ).set_fill(BG, opacity=1)
        world_band.move_to(UP * 2.0)

        gauges = VGroup(*[
            Dot(radius=0.07, color=SKY)
            for _ in range(28)
        ])
        gauges.arrange_in_grid(rows=4, cols=7, buff=0.35)
        gauges.move_to(world_band.get_center())

        gauge_label = Text("5,680 rivers WITH gauges", font='sans-serif', color=SKY, font_size=28)
        gauge_label.scale_to_fit_width(config.frame_width * 0.78)
        gauge_label.next_to(world_band, DOWN, buff=0.3)

        self.play(Create(world_band), FadeIn(gauges), run_time=1.2)
        self.play(Write(gauge_label), run_time=1.0)
        self.wait(0.6)

        setup_group = VGroup(world_band, gauges, gauge_label)

        # Funnel into a neural net triangle shape
        net_in = VGroup(*[Dot(radius=0.06, color=SKY) for _ in range(5)]).arrange(DOWN, buff=0.28)
        net_mid = VGroup(*[Dot(radius=0.06, color=ACCENT) for _ in range(4)]).arrange(DOWN, buff=0.32)
        net_out = Dot(radius=0.09, color=WARN)
        net_in.move_to(LEFT * 1.6)
        net_mid.move_to(ORIGIN)
        net_out.move_to(RIGHT * 1.6)

        net_lines = VGroup()
        for a in net_in:
            for b in net_mid:
                net_lines.add(Line(a.get_center(), b.get_center(), stroke_width=1, color=INK, stroke_opacity=0.35))
        for b in net_mid:
            net_lines.add(Line(b.get_center(), net_out.get_center(), stroke_width=1, color=INK, stroke_opacity=0.35))

        net_group = VGroup(net_lines, net_in, net_mid, net_out)
        net_group.move_to(UP * 0.3)

        river = Text("A river with NO gauge", font='sans-serif', color=WARN, font_size=30)
        river.scale_to_fit_width(config.frame_width * 0.8)
        river.next_to(net_group, DOWN, buff=0.6)

        self.play(FadeOut(setup_group), run_time=0.6)
        self.play(Create(net_lines), FadeIn(net_in), FadeIn(net_mid), FadeIn(net_out), run_time=1.3)
        self.play(Write(river), run_time=1.0)
        self.wait(0.8)

        net_full = VGroup(net_group, river)
        self.play(FadeOut(net_full), run_time=0.6)

        fact = Text(
            "Trained on 5,680 gauges worldwide,\nthis AI forecasts extreme floods\nin ungauged rivers 5 days out,\nas reliably as today's same-day warning.\n(Nearing et al., Nature, 2024)",
            font='sans-serif', color=INK, font_size=34, line_spacing=1.25,
        )
        fact.scale_to_fit_width(config.frame_width * 0.86)
        fact.move_to(DOWN * 1.0)

        self.play(FadeIn(fact), run_time=1.0)
        self.wait(3.0)

        self.play(FadeOut(fact), run_time=0.6)

        punch = Text(
            "No sensor needed.\nThe data already exists\nsomewhere else on Earth.",
            font='sans-serif', color=ACCENT, font_size=40, line_spacing=1.2,
        )
        punch.scale_to_fit_width(config.frame_width * 0.84)
        punch.move_to(ORIGIN)

        self.play(FadeIn(punch), run_time=1.0)
        self.wait(2.0)
        self.play(FadeOut(punch), FadeOut(hook), run_time=0.6)

        endcard(self)
