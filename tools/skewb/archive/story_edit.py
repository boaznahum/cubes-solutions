"""Done, for the record: the one-time edit of 2026-12-26 that put the story in guides/skewb/index.html (#113).
Do not run it again: it would add the story a second time."""
P='guides/skewb/index.html'; s=open(P).read()
def sub(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
sub('    <li><a href="#step1">Step 1: the white face</a>\n','    <li><a href="#story">The story: all 4 steps</a></li>\n    <li><a href="#step1">Step 1: the white face</a>\n')
sub('  <h2 id="step1">','''  <h2 id="story">The story: all 4 steps</h2>
  <p><strong>First the corners, then the centres.</strong> Every turn moves corners and centres together. But one longer sequence moves three centres and no corner, so the centres can wait until the end.</p>
  <ul>
    <li><strong>White goes at the bottom.</strong> There, a Left or Right move touches only one of the four white corners, so the others stay safe.</li>
    <li><strong>The yellow corners come almost free.</strong> When the white corners are in, the four yellow ones are in their places too. They can only be twisted.</li>
    <li><strong>The centres come last,</strong> yellow first, then the four on the sides.</li>
  </ul>
  <p>Each step starts where the one before ends and keeps its work.</p>
  <table>
    <tr><th>Step</th><th>Starts from</th><th>Goal when done</th><th>Parity?</th></tr>
    <tr><td><a href="#step1">1. White face</a></td><td>A scramble</td><td>The white centre and the four white corners at the bottom, their side colours matching</td><td>No</td></tr>
    <tr><td><a href="#step2">2. Yellow corners</a></td><td>Step 1: 0, 2 or 4 corners show yellow on top</td><td>All four show yellow on top: every corner is done</td><td>No: never 1 or 3</td></tr>
    <tr><td><a href="#step3">3. Yellow centre</a></td><td>Step 2. Already on top? Skip this step</td><td>The yellow centre on top</td><td>No</td></tr>
    <tr><td><a href="#step4">4. Last centres</a></td><td>Step 3: 0, 1 or 4 side centres are right</td><td>Solved</td><td>No: never 2 or 3</td></tr>
  </table>
  <p class="back"><a href="#contents">↑ Contents</a></p>

  <h2 id="step1">''')
open(P,'w').write(s)
