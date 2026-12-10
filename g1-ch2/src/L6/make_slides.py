import sys; sys.path.insert(0, '/home/claude/g1c2'); import mk
n = 6
P = [mk.cover(n, 'c6-starter', 'HDB flats at night with lit windows'),
 mk.starter(n, "Let's see what you remember from Lesson 5 :D", 'From Lesson 5 and Chapter 1', 'The kilowatt-hour is a unit of energy, not power.'),
 mk.story(n, 'Why did electricity bills jump in 2020?', [('hdbnight', '__HDB__', 'HDB flats at night with lit windows'), ('aircon', '__AIRCON__', 'An air-conditioner on a bedroom wall')], [
  ('Singapore, 7 April 2020', 'The circuit breaker begins. Schools move to home-based learning, and most people work from home.', 'Families stay at home all day for weeks.', 'What did families switch on?', 'hdbnight'),
  ('Fans, air-conditioners and laptops', 'Air-conditioners, fans, computers and rice cookers run all day. In May, households use about 22&#160;% more electricity than in February.', 'Meter readers stop visiting homes, so the bills for April and May are estimates.', 'What happened in June?', 'aircon'),
  ('June 2020', 'Meter readers return. Many families open bills that are much higher than usual.', 'The bills now include the extra electricity used during the months at home.', 'Your turn', 'aircon'),
  ('Today’s question', 'Suggest why the families’ electricity bills increased.', 'Tell your partner. What does an electricity bill measure?', None, 'hdbnight')]),
 mk.staged(n, 'c6-kwh', 'st-kwh', 'What is a kilowatt-hour?', 'Textbook pp. 47 to 48 | outcome (m)'),
 mk.staged(n, 'c6-calc1', 'st-calc1', 'How much does a night of air-conditioning cost?', 'Textbook p. 48 | outcome (m)', mode='solve', pill='SOLVE', kind='practice'),
 mk.staged(n, 'c6-calc2', 'st-calc2', 'How much energy does a hair dryer use?', 'Textbook p. 47 | outcome (m)', mode='solve', pill='SOLVE', kind='practice'),
 mk.staged(n, 'c6-bill', 'st-bill', 'What does an electricity bill tell us?', 'Textbook p. 48 | outcome (n)'),
 mk.staged(n, 'c6-calc3', 'st-calc3', 'What is the cost of a month of electricity?', 'Textbook p. 48 | outcomes (m) and (n)', mode='solve', pill='SOLVE', kind='practice'),
 mk.lab(n, 'c6-lab-bill', 'Can you work out the Tan family’s bill?', 'Workbook 2.5B | outcomes (m) and (n)', 'The game', 'Bill Buster',
        'Level 1. Work out the electrical energy used by each appliance in the Tan family’s flat, then the bill for the month.', 'meter', 'A household electricity meter'),
 mk.staged(n, 'c6-waste', 'st-waste', 'Why should we reduce electrical energy wastage?', 'Textbook p. 49 | outcome (o)'),
 mk.lab(n, 'c6-lab-bill2', 'Can you cut the bill with only three changes?', 'Workbook Mastering Your Learning | outcome (o)', 'The game', 'Bill Buster',
        'Levels 2 and 3. Cut the Tan family’s month below 300 kW h with only three changes. Choose the changes that save the most.', 'aircon', 'An air-conditioner on a bedroom wall'),
 mk.sorter(n, 'c6-sorter', 'c6-sort-app', 'Does each action reduce electrical energy wastage?', 'Textbook p. 49 | outcome (o)'),
 mk.exitq(n, ['c6-x1', 'c6-x2', 'c6-x3', 'c6-x4'], 'Outcomes (m) to (o)')]
mk.write('/home/claude/g1c2/L6/slides.html', P)
