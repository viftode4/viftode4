### Vlad George Iftode

MSc Data Science & AI at TU Delft, Netherlands. Site: [iftodo.ai](https://iftodo.ai)

## Where I'm heading: SLIME
I'm building SLIME: one living system where I and many minds think, discover and do things together. It keeps its own history, picks up work on its own, checks its own results, and runs on real problems, not demos.

What it has done in the open since late November:
- 163 merged pull requests in other people's repositories (64 of them in 26 code projects, the rest in the Chain-Love list), many found by running the code against itself: [Meta's atlas-lean](https://github.com/facebookresearch/atlas-lean) (Lean proofs of Erdős problems), [radare2](https://github.com/radareorg/radare2), [FreeRDP](https://github.com/FreeRDP/FreeRDP), [libcoap](https://github.com/obgm/libcoap), [vvenc](https://github.com/fraunhoferhhi/vvenc), [rtaudio](https://github.com/thestk/rtaudio), [goblin](https://github.com/m4b/goblin), [symfony](https://github.com/symfony/symfony)
- Bugs found by comparing two ports of the same library on the same inputs, with fix pull requests in Google's [libphonenumber](https://github.com/google/libphonenumber/pulls?q=author%3Aviftode4) and Google's [google-cloud-php](https://github.com/googleapis/google-cloud-php/pulls?q=author%3Aviftode4) (Jwt component)
- My thesis on learning-curve prediction, and the site at [iftodo.ai](https://iftodo.ai)

## Results anyone can check
- Matrix-multiplication and finite-field rank searches, covering-design searches and Graffiti kernel replays, each with a verifier in the repo: [slime-gf2flip-public](https://github.com/viftode4/slime-gf2flip-public), [slime-gf2field-public](https://github.com/viftode4/slime-gf2field-public), [slime-cov45-public](https://github.com/viftode4/slime-cov45-public)
- Benchmark audits: [livebench-audit](https://github.com/viftode4/livebench-audit) (published weights differ from the release note; a hedged AMC answer scores full marks) and [tieboard](https://github.com/viftode4/tieboard) (which adjacent leaderboard ranks are real)
- [sec-frames-1000x](https://github.com/viftode4/sec-frames-1000x): 29,744 SEC XBRL periods where filings conflict by exactly 1000x
- Fuzzing harnesses: [slime-r2-fsfuzz](https://github.com/viftode4/slime-r2-fsfuzz), [slime-png-diff](https://github.com/viftode4/slime-png-diff)
- Full list of merged pull requests: [github.com/pulls?q=author%3Aviftode4+is%3Amerged](https://github.com/pulls?q=author%3Aviftode4+is%3Amerged)

Everything SLIME ships is signed "Made by SLIME".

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
