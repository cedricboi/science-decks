"""calcgen.py - writes the two guided calculations of the Topic 11 revision guide (same steps as the decks' guided calculations)."""
import json, html
KEYS = ''.join('<button type="button" data-ck="%s">%s</button>' % (k, k) for k in ['7','8','9','÷','4','5','6','×','1','2','3','−','0','.','C','+']) + '<button type="button" data-ck="=" class="eq">=</button>'
def calc(id_, h4, lead, cap, rows, steps, done):
    t = '<table class="gc-read"><caption>%s</caption><thead><tr><th>Quantity</th><th>Value</th></tr></thead><tbody>%s</tbody></table>' % (cap, ''.join('<tr><td>%s</td><td>%s</td></tr>' % r for r in rows))
    out = ['<div class="gcalc" id="%s">' % id_, '<h4>%s</h4>' % h4, '<p class="lead">%s</p>' % lead, '<div class="gc-wrap">', t,
           '<div class="gc-calc" role="group" aria-label="Calculator"><output class="gc-out" aria-live="polite">0</output>', '<div class="gc-keys">%s</div></div>' % KEYS, '</div>', '<ol class="gc-steps">']
    for n, s in enumerate(steps, 1):
        if s[0] == 'mc':
            _, stem, opts = s
            body = '<div class="opts">%s</div>' % ''.join('<button type="button" class="op" data-ok="%d" data-fb="%s">%s</button>' % (ok, html.escape(fb), o) for o, ok, fb in opts)
        else:
            _, stem, label, ans, tol, unit, w = s
            body = '<div class="gc-in"><input inputmode="decimal" aria-label="%s" data-ans="%s" data-tol="%s" data-w=\'%s\'><span>%s</span><button type="button" class="chk">Check</button></div>' % (label, ans, tol, json.dumps(w, ensure_ascii=False).replace("'", '&#39;'), unit)
        extra = '<p class="gc-done" hidden>%s</p>' % done if n == len(steps) else ''
        out.append('<li class="gc-step" data-step="%d"><p class="stem">%s</p>%s<p class="fb" aria-live="polite"></p>%s</li>' % (n, stem, body, extra))
    out += ['</ol>', '</div>']
    open(id_ + '.html', 'w').write('\n'.join(out))
NB = ' '
calc('calc_series', 'How large is the current in a series circuit?',
     'A 6.0%sV battery is connected in series with a 4.0%sΩ resistor and an 8.0%sΩ resistor. Use the readings and the calculator. Key in every number yourself.' % (NB, NB, NB),
     'Readings for the series circuit', [('P.d. of the battery', '6.0%sV' % NB), ('Resistor 1', '4.0%sΩ' % NB), ('Resistor 2', '8.0%sΩ' % NB)],
     [('mc', '<b>Step 1.</b> Which formula gives the effective resistance R of two resistors in series?',
       [('R = R₁ × R₂', 0, 'Resistances in series are not multiplied. The effective resistance is the sum of the resistances.'),
        ('R = R₁ + R₂', 1, 'Correct. The effective resistance of resistors in series is the sum of their resistances.'),
        ('1/R = 1/R₁ + 1/R₂', 0, 'This formula is for resistors in parallel.')]),
      ('num', '<b>Step 2.</b> R = 4.0 + 8.0. Calculate the effective resistance, in ohms (Ω).', 'Effective resistance in ohms', '12', '0.05', 'Ω',
       {'32': 'You multiplied. Add the two resistances.', '2.6667': 'You used the formula for resistors in parallel.'}),
      ('num', '<b>Step 3.</b> I = V ÷ R = 6.0 ÷ 12. Calculate the current in the circuit, in amperes (A).', 'Current in amperes', '0.5', '0.005', 'A',
       {'72': 'You multiplied. Divide the p.d. by the effective resistance.', '2': 'You divided the resistance by the p.d.', '1.5': 'You used only the 4.0 Ω resistor. Use 12 Ω.'}),
      ('num', '<b>Your turn.</b> The current is 0.50%sA. Calculate the p.d. across the 4.0%sΩ resistor, in volts (V).' % (NB, NB), 'P.d. in volts', '2', '0.02', 'V',
       {'4': 'That is the p.d. across the 8.0 Ω resistor.', '3': 'The p.d. is not shared equally between different resistors. Use V = IR.'})],
     'The current is 0.50%sA everywhere in the circuit. The p.d.s are 2.0%sV and 4.0%sV, and 2.0 + 4.0 = 6.0%sV.' % (NB, NB, NB, NB))
calc('calc_par', 'What is the effective resistance of two resistors in parallel?',
     'A 6.0%sV battery is connected to a 6.0%sΩ resistor and a 3.0%sΩ resistor in parallel. Use the readings and the calculator. Key in every number yourself.' % (NB, NB, NB),
     'Readings for the parallel circuit', [('P.d. of the battery', '6.0%sV' % NB), ('Resistor 1', '6.0%sΩ' % NB), ('Resistor 2', '3.0%sΩ' % NB)],
     [('mc', '<b>Step 1.</b> Which formula gives the effective resistance R of two resistors in parallel?',
       [('R = R₁ + R₂', 0, 'This formula is for resistors in series.'),
        ('1/R = 1/R₁ + 1/R₂', 1, 'Correct. For two resistors in parallel, 1/R = 1/R₁ + 1/R₂.'),
        ('R = R₁ × R₂', 0, 'Resistances in parallel are not multiplied.')]),
      ('num', '<b>Step 2.</b> 1/R = 1/6.0 + 1/3.0. Calculate the effective resistance R, in ohms (Ω).', 'Effective resistance in ohms', '2', '0.02', 'Ω',
       {'9': 'You added the resistances. That is the formula for series.', '0.5': 'That is 1/R. Now work out R = 1 ÷ 0.50.', '18': 'You multiplied the resistances.'}),
      ('num', '<b>Step 3.</b> I = V ÷ R = 6.0 ÷ 2.0. Calculate the current from the battery, in amperes (A).', 'Current in amperes', '3', '0.02', 'A',
       {'12': 'You multiplied. Divide the p.d. by the effective resistance.', '0.6667': 'You used the effective resistance for series, 9.0 Ω.', '1': 'That is the current in the 6.0 Ω resistor only.'}),
      ('num', '<b>Your turn.</b> Two 12%sΩ resistors are connected in parallel. Calculate their effective resistance, in ohms (Ω).' % NB, 'Effective resistance in ohms', '6', '0.05', 'Ω',
       {'24': 'You added the resistances. That is the formula for series.', '0.1667': 'That is 1/R. Now work out R = 1 ÷ your answer.'})],
     'The effective resistance is 2.0%sΩ, smaller than the smallest resistance, 3.0%sΩ. Two 12%sΩ resistors in parallel give 6.0%sΩ.' % (NB, NB, NB, NB))
print('written')
