import sys
import re

BUTTON_EXP = r'\[([\w\-\>\*\/]+)\]'

def apply_button(display: str, button: str) -> str:
    if button == 'oct':
        return oct(int(display))[2:]
    elif button == 'bksp':
        return display[:-1] or '0'
    elif button[0] == '*':
        return str(int(display) * int(button[1:]))
    elif button[0] == '/':
        return str(int(display) // int(button[1:]))
    elif '->' in button:
        old, new = button.split('->')
        return display.replace(old, new)
    else:
        if display == '0':
            return button
        return display + button


def reachable(buttons: tuple[str], displays: tuple[str], presses: int) -> tuple[str]:
    if presses == 0:
        return displays
    
    next_displays = set()
    for display in displays:
        for button in buttons:
            next_display = apply_button(display, button)
            print(next_display.rjust(5, '0'), display, button)
            next_displays.add(next_display)

    return tuple(set(reachable(buttons, next_displays, presses - 1)))

def solve(buttons: tuple[str]) -> int:
    return sum(map(int, reachable(buttons, ('0',), 3)))

def parse() -> list[str]:
    raw = sys.stdin.read().strip()
    # raw = '[9] [*9] [/2] [1->9] [oct] [bksp]'
    return tuple(re.findall(BUTTON_EXP, raw))

if __name__ == '__main__':
    print(solve(parse()))
