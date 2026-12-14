# Quest Deadline Guardian

A small GenLayer app for quest farmers juggling many programs with
different resets and deadlines.

- **Contract** (`quest_deadline_guardian.py`): takes a quest
  description + days remaining, returns `DO_TODAY`, `THIS_WEEK`,
  `CAN_WAIT`, or `DROP_IT` by validator consensus. Deterministic
  rules handle free-expires-today and paid-deadline-pressure without
  an LLM. Only verdict, reason code, and counters are stored.
- **Frontend** (`index.html`): static page that reads live contract
  state (`get_last_assessment`, `get_stats`) from Studio Next via
  genlayer-js and links to the explorer. Open it with any static
  server, e.g. `npx serve .`

## Deployment

See `deployment.json` (Studio Next, chain 61997). Explorer:
https://explorer-studio-next.genlayer.com/address/0x152386C36f6388Ab3aCCCD88081f71cbc0a8d8b4

## Tests

1. Hard rule: free quest expiring today → `DO_TODAY`.
2. LLM consensus: months-old program needing a paid NFT mint and
   real-fund trading → judged by validators (recorded in
   deployment.json).

## Live app

https://legondary.github.io/quest-deadline-guardian/ — reads live
contract state without a wallet; the Assess button writes
`assess_quest` through a browser wallet on Studio Next (chain
61997, test GEN only, no real funds).
