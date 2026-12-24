### Vlad George Iftode

MSc Data Science & AI at TU Delft, Netherlands. Site: [iftodo.ai](https://iftodo.ai)

## Where I'm heading: SLIME
I'm building SLIME: one living system where I and many minds think, discover and do things together. It keeps its own history, picks up work on its own, checks its own results, and runs on real problems, not demos.

What it has done in the open since late November:
- 253 pull requests from this account have been merged into other people's projects (as of 24 Dec; [recount it on GitHub](https://github.com/pulls?q=is%3Apr+author%3Aviftode4+is%3Amerged+-user%3Aviftode4))
- [See which pull requests other projects merged](https://github.com/viftode4/slime-merged-ledger/tree/main/verified). The ledger checks whether each description credited SLIME before another account merged the change. Each entry links to the upstream discussion and commit.
- Bugs found by comparing two ports of the same library on the same inputs, with fix pull requests in Google's [libphonenumber](https://github.com/google/libphonenumber/pulls?q=author%3Aviftode4) and Google's [google-cloud-php](https://github.com/googleapis/google-cloud-php/pulls?q=author%3Aviftode4) (Jwt component)
- My thesis on learning-curve prediction, and the site at [iftodo.ai](https://iftodo.ai)

## About the pull requests
Pull requests from this account that end with "Made by SLIME" were written by SLIME, an automated system built on language models. Vlad runs it and answers for it. The author may not have read a given diff before it is opened. Each one is tested before it is sent, and a maintainer who prefers not to take such changes can close the PR with no objection. [The ledger](https://github.com/viftode4/slime-merged-ledger/tree/main/verified) lists which ones were merged.

## Results anyone can check
- Matrix-multiplication and finite-field rank searches, covering-design searches and Graffiti kernel replays, each with a verifier in the repo: [slime-gf2flip-public](https://github.com/viftode4/slime-gf2flip-public), [slime-gf2field-public](https://github.com/viftode4/slime-gf2field-public), [slime-cov45-public](https://github.com/viftode4/slime-cov45-public)
- Benchmark audits: [livebench-audit](https://github.com/viftode4/livebench-audit) (published weights differ from the release note; a hedged AMC answer scores full marks) and [tieboard](https://github.com/viftode4/tieboard) (which adjacent leaderboard ranks are real)
- [SEC XBRL scale conflicts](https://github.com/viftode4/sec-frames-1000x): 29,744 filer–concept–period pairs with reported USD values about 1,000× apart in magnitude, including 29,632 exact magnitude matches
- Fuzzing harnesses: [slime-r2-fsfuzz](https://github.com/viftode4/slime-r2-fsfuzz), [slime-png-diff](https://github.com/viftode4/slime-png-diff)
- Full ledger, rebuilt from GitHub search: [slime-merged-ledger](https://github.com/viftode4/slime-merged-ledger)

## Earlier work: TrustChain

I'm building TrustChain, an open-source trust layer for AI agents. The idea: every agent-to-agent interaction creates a bilateral cryptographic record signed by both parties. Trust scores come from real interaction history, computed via max-flow network analysis so fake identities can't game the system.

It's based on the [TrustChain protocol](https://doi.org/10.1016/j.future.2020.01.031) from TU Delft (Otte, de Vos, Pouwelse). I extended it with NetFlow trust computation and filed an [IETF draft](https://datatracker.ietf.org/doc/draft-viftode-trustchain-trust/). Also submitted a response to the [NIST CAISI RFI](https://www.regulations.gov/docket/NIST-2025-0035) on AI agent security.

```python
pip install trustchain-py

from trustchain import with_trust

@with_trust(name="my-agent")
def main():
    ...  # all HTTP calls now go through the trust proxy
```

| Repo | What |
|------|------|
| [trustchain](https://github.com/viftode4/trustchain) | Rust core, QUIC P2P, HTTP proxy, dashboard, MCP server |
| [trustchain-py](https://github.com/viftode4/trustchain-py) | Python SDK, @with_trust decorator, CLI, framework integrations |
| [trustchain-js](https://github.com/viftode4/trustchain-js) | TypeScript SDK, OpenClaw plugin |
| [trustchain-agent-os](https://github.com/viftode4/trustchain-agent-os) | Adapters for 12 agent frameworks, MCP gateway |


## Other stuff
- [research-copilot](https://github.com/viftode4/research-copilot) - Autonomous ML research (or could be anything you d like)
- [hackaton-dublin](https://github.com/viftode4/hackaton-dublin) - Skyly: 3D data center feasibility estimator for Earth/Moon/Mars. React, Three.js, Rust, Solana. HackEurope Dublin 2026
- [haxbet](https://github.com/viftode4/haxbet) - Stock market for hackathon ideas. Hit 130 concurrent users, patched live to fix botting. HackEurope Dublin 2026
- [partydrinks](https://github.com/viftode4/partydrinks) - OutDrink your friends. Live drink stats for parties
- [claude-usage-widget](https://github.com/viftode4/claude-usage-widget) - Track your Claude API usage
- [Spotify-Ranker](https://github.com/viftode4/Spotify-Ranker) - Rank Spotify albums against each other
- [Computer-Graphics-project](https://github.com/viftode4/Computer-Graphics-project) - C++ renderer, built for uni
- [Chess](https://github.com/viftode4/Chess) - Chess game in NodeJS
