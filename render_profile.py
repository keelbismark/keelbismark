"""Generate the profile's static SVG artwork with the Python standard library."""
from pathlib import Path
from html import escape

ROOT = Path(__file__).parent / 'assets'
THEMES = {
    'light': ('#F0EDE6', '#1C1917', '#625B52', '#CCC5B9', '#8E0000'),
    'dark': ('#14120F', '#F0EDE6', '#B1A89B', '#39342D', '#D16A60'),
}


def render(theme):
    bg, ink, muted, line, accent = THEMES[theme]

    def text(x, y, value, size=16, color=ink, family='sans', extra=''):
        fonts = {'sans': 'Arial, Helvetica, sans-serif',
                 'serif': 'Georgia, Times New Roman, serif',
                 'mono': 'Consolas, Courier New, monospace'}
        return f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" font-family="{fonts[family]}" {extra}>{escape(value)}</text>'

    def rule(x, y, x2, y2, color=line):
        return f'<path d="M{x} {y} L{x2} {y2}" fill="none" stroke="{color}"/>'

    def canvas(height, title, elements):
        return (f'<svg xmlns="http://www.w3.org/2000/svg" width="800" height="{height}" '
                f'viewBox="0 0 800 {height}" role="img"><title>{escape(title)}</title>'
                f'<rect width="800" height="{height}" fill="{bg}"/>' + ''.join(elements) + '</svg>\n')

    hero = [text(38, 39, 'KEELBISMARCK / INDEPENDENT DEVELOPER', 11, muted, 'mono', 'letter-spacing="1.1"'),
            rule(38, 57, 762, 57),
            text(34, 134, 'KeelBismarck', 68, ink, 'serif'),
            text(38, 192, 'From the interface', 37, ink, 'serif'),
            text(38, 236, 'to the infrastructure.', 37, accent, 'serif', 'font-style="italic"'),
            text(38, 292, 'Web. Native. Automation. Systems.', 17, muted),
            rule(38, 326, 762, 326),
            text(38, 355, 'ONE PROBLEM. EVERY LAYER.', 11, muted, 'mono', 'letter-spacing="1.5"')]
    # A continuous folded line: the same thread travels across different layers.
    hero += ['<g fill="none" stroke="' + line + '" stroke-width="1">',
             '<path d="M637 95 L727 147 L727 250 L637 302 L547 250 L547 147 Z"/>',
             '<path d="M547 147 L637 198 L727 147 M637 198 L637 302"/>',
             '<path d="M592 121 L682 173 L682 276 M547 198 L637 250 L727 198"/>', '</g>',
             f'<path d="M592 121 L637 147 L637 198 L682 224 L682 276" fill="none" stroke="{accent}" stroke-width="2.5"/>']
    for x, y in [(592, 121), (637, 198), (682, 276)]:
        hero.append(f'<circle cx="{x}" cy="{y}" r="4" fill="{bg}" stroke="{accent}" stroke-width="2"/>')
    ROOT.joinpath(f'portrait-{theme}.svg').write_text(canvas(382, 'KeelBismarck — from the interface to the infrastructure', hero), encoding='utf-8')

    practice = [text(38, 36, 'HOW I THINK ABOUT SOFTWARE', 11, muted, 'mono', 'letter-spacing="1.5"'),
                rule(38, 55, 762, 55)]
    rows = [ ('01', 'The interaction', 'Interfaces with their own character.', 'TypeScript / Kotlin / C#'),
             ('02', 'The machinery', 'State, workflows and integrations.', 'Python / Go / PostgreSQL'),
             ('03', 'The foundation', 'Transport, tooling and simulation.', 'Rust / Java / Linux') ]
    for i, (number, title, description, stack) in enumerate(rows):
        y = 98 + i * 108
        practice += [text(38, y, number, 13, accent, 'mono'),
                     text(86, y, title, 27, ink, 'serif'),
                     text(86, y + 28, description, 16, muted),
                     text(86, y + 50, stack, 12, muted, 'mono'),
                     rule(38, y + 72, 762, y + 72)]
    practice += [rule(716, 88, 716, 335, accent)]
    for y in (91, 199, 307):
        practice.append(f'<circle cx="716" cy="{y}" r="5" fill="{bg}" stroke="{accent}" stroke-width="2"/>')
    ROOT.joinpath(f'practice-{theme}.svg').write_text(canvas(398, 'One practice, across the whole system', practice), encoding='utf-8')


if __name__ == '__main__':
    ROOT.mkdir(exist_ok=True)
    for theme in THEMES:
        render(theme)
