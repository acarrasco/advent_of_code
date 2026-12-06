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


def reachable(buttons: tuple[str], displays: tuple[str]) -> tuple[str]:    
    next_displays = set()
    for display in displays:
        for button in buttons:
            next_display = apply_button(display, button)
            if len(next_display) <= 4:
                print(next_display.rjust(5, '0'), display, button)
                next_displays.add(next_display)

    if set(displays) == next_displays:
        return displays

    return tuple(set(reachable(buttons, next_displays)))

def solve(buttons: tuple[str]) -> int:
    return sum(map(int, reachable(buttons, ('0',))))

def parse() -> list[str]:
    raw = sys.stdin.read().strip()
    # raw = '[9] [*9] [/2] [1->9] [oct] [bksp]'
    return tuple(re.findall(BUTTON_EXP, raw))

if __name__ == '__main__':
    print(solve(parse()))
