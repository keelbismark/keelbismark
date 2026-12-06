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

    hero = [rule(38, 38, 762, 38),
            text(34, 120, 'KeelBismarck', 68, ink, 'serif'),
            text(38, 183, 'From the interface', 37, ink, 'serif'),
            text(38, 227, 'to the infrastructure.', 37, accent, 'serif', 'font-style="italic"'),
            rule(38, 273, 762, 273)]
    # A continuous folded line: the same thread travels across different layers.
    hero += ['<g fill="none" stroke="' + line + '" stroke-width="1">',
             '<path d="M637 67 L727 119 L727 222 L637 274 L547 222 L547 119 Z"/>',
             '<path d="M547 119 L637 170 L727 119 M637 170 L637 274"/>',
             '<path d="M592 93 L682 145 L682 248 M547 170 L637 222 L727 170"/>', '</g>',
             f'<path d="M592 93 L637 119 L637 170 L682 196 L682 248" fill="none" stroke="{accent}" stroke-width="2.5"/>']
    for x, y in [(592, 93), (637, 170), (682, 248)]:
        hero.append(f'<circle cx="{x}" cy="{y}" r="4" fill="{bg}" stroke="{accent}" stroke-width="2"/>')
    ROOT.joinpath(f'portrait-{theme}.svg').write_text(canvas(300, 'KeelBismarck — from the interface to the infrastructure', hero), encoding='utf-8')


if __name__ == '__main__':
    ROOT.mkdir(exist_ok=True)
    for theme in THEMES:
        render(theme)
