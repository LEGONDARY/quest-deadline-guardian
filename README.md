# Quest Deadline Guardian

A small GenLayer app for quest farmers juggling many programs with
different resets and deadlines.

- **Contract** (`quest_deadline_guardian.py`): takes a quest
  description + days remaining, returns `DO_TODAY`, `THIS_WEEK`,
  `CAN_WAIT`, or `DROP_IT` by validator consensus. Deterministic
  rules handle free-expires-today and affirmative paid-deadline
  pressure without an LLM; negated mentions ("no deposit
  required") never trigger the paid shortcut, and ambiguous cases
  go to semantic validator consensus. Only verdict, reason code,
  and counters are stored.
- **Frontend** (`index.html`): static page that reads live contract
  state (`get_last_assessment`, `get_stats`) from Studio Next via
  genlayer-js and links to the explorer. Open it with any static
  server, e.g. `npx serve .`

## Deployment

See `deployment.json` (Studio Next, chain 61997). Explorer:
https://explorer-studio-next.genlayer.com/address/0xC87608988CaE01DB52CC519EB2b36c6b86f9EbC3

## Tests

1. Hard rule: free quest due today, "no deposit required" →
   `DO_TODAY`.
2. Hard rule: quest due today, affirmative "deposit required" →
   `DROP_IT`.
3. Local negation routing: `python3 test_negation.py`.

## Live app

https://legondary.github.io/quest-deadline-guardian/ — reads live
contract state without a wallet; the Assess button writes
`assess_quest` through a browser wallet on Studio Next (chain
61997, test GEN only, no real funds).
