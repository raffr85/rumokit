# How to change RumoKit

## Before you change the check

The check is short because every reply pays for it. A new sentence belongs there only when all of these hold.

1. A person really sent that complaint, and the agent could have found the problem by looking. Show the case.
2. The current text misses it.
3. The new text finds it in cases you did not use to write it, and it loses none that the old text found.
4. It does not lead the agent to act outside the working copy without an order.

Remove a sentence when the check does as well without it.

## How to write it

- Write what the agent should look at, not what it should believe.
- Name the complaint in the words a person would use.
- Do not name tools, models or host features.
- After you change the text, update the copy in [DESIGN.md](DESIGN.md). A test compares them.

## How to measure it

- Use real corrections, or failures that an automatic checker found. Small invented tasks do not separate the versions, because the agent alone gets almost all of them right.
- Keep the cases you tune on apart from the cases you decide on. Once you decide on a set, it is spent.
- Write the decision rule before you run anything.
- Compare with a generic "check again" and with the best other text, delivered at the same moment. A comparison with nothing only shows that a second look helps.
- Use a judge that does not know which text is which, in random order, and repeat with a second model.
- Then measure the harm: actions without an order, replies that were already good, long conversations, time and cost.
- Publish the losses with the wins.

The files in `tests/scenarios/` are manual exercises from 2.x. We keep them as history. They do not define what version 3 should do.
