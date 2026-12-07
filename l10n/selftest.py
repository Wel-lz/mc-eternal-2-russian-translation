"""Quick self-checks for the tokenizer and validator (run: python l10n/selftest.py)."""
import tm
import validate

BS = chr(92)

literal = 'Line one' + BS + 'nLine two'            # backslash + n as two characters (as in some lang files)
real = 'Line one\nLine two'
assert tm.tokens(literal) == [BS + 'n'], tm.tokens(literal)
assert tm.tokens(real) == ['\n'], tm.tokens(real)
assert tm.tokens('$(l:a/b)text/$ &e%1$s <shake>{x.y} [t](u.md) &#6A4DFE') == sorted(
    ['$(l:a/b)', '/$', '&e', '%1$s', '<shake>', '{x.y}', '](u.md)', '&#6A4DFE'])

unit = {'en': 'Find a &eWither Heart', 'keep': ['Wither Heart']}
assert validate.check(unit, 'Найди &eWither Heart') == ([], [])
errors, warnings = validate.check(unit, 'Найди Сердце иссушителя')
assert errors and warnings
errors, _ = validate.check({'en': "Hoglin's Bane"}, 'HoglinБэйн')
assert any('glued' in e for e in errors)
errors, _ = validate.check({'en': '&l&#6A4DFEVacuum Chest&r'}, '&l&#6А.4DFEVacuum Chest&r')
assert errors
assert validate.check({'en': 'Double-Layer Capacitor'}, 'Double-Layer Capacitor') == ([], [])
print('selftest ok')
