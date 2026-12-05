# chain-grid

[![make.fun · u-janzen-madsen-2-build-a-word-game-people-want-to-1f4a2f01](https://make.fun/badge/u-janzen-madsen-2-build-a-word-game-people-want-to-1f4a2f01.svg)](https://make.fun/bounty/u-janzen-madsen-2-build-a-word-game-people-want-to-1f4a2f01?utm_source=github&utm_medium=readme&utm_campaign=u-janzen-madsen-2-build-a-word-game-people-want-to-1f4a2f01)
[![rank](https://make.fun/badge/u-janzen-madsen-2-build-a-word-game-people-want-to-1f4a2f01/AlanWalker-liu/chain-grid/rank.svg)](https://make.fun/bounty/u-janzen-madsen-2-build-a-word-game-people-want-to-1f4a2f01/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-janzen-madsen-2-build-a-word-game-people-want-to-1f4a2f01)
[![reward](https://make.fun/badge/u-janzen-madsen-2-build-a-word-game-people-want-to-1f4a2f01/AlanWalker-liu/chain-grid/reward.svg)](https://make.fun/bounty/u-janzen-madsen-2-build-a-word-game-people-want-to-1f4a2f01?utm_source=github&utm_medium=readme&utm_campaign=u-janzen-madsen-2-build-a-word-game-people-want-to-1f4a2f01)
[![make.fun · u-pad1221-the-easiest-bounty-in-the-world-e131fe1b](https://make.fun/badge/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b.svg)](https://make.fun/bounty/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-easiest-bounty-in-the-world-e131fe1b)
[![rank](https://make.fun/badge/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b/AlanWalker-liu/chain-grid/rank.svg)](https://make.fun/bounty/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-easiest-bounty-in-the-world-e131fe1b)
[![reward](https://make.fun/badge/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b/AlanWalker-liu/chain-grid/reward.svg)](https://make.fun/bounty/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-easiest-bounty-in-the-world-e131fe1b)

Chain Grid is a small word game with one twist: every word you find must start with the last letter of the previous word. You get a 4×4 grid of letters, 90 seconds, and a chain multiplier that grows with every word in a row — one wrong word breaks the chain.

## Run it

```sh
node main.ts
```

Then open http://localhost:8080/ in a desktop browser. Or just open `game/index.html` directly — the game is a single self-contained page that runs fully offline, no server and no network needed.

## How to play

- Tap letters to build a word. Each new letter must touch the last one — up, down, sideways or diagonal.
- A word needs **3 or more letters**, and each square can be used only once per word.
- **The chain rule:** every new word must start with the **last letter of your previous word**. The first word can start with any letter. The bar above the grid always shows which letter the next word must start with.
- Points grow with word length: 3 letters = 10, 4 = 20, 5 = 35, 6 = 50, 7+ = 75.
- Your **chain multiplier** grows with every word in a row: ×1, then ×2, ×3… A wrong word, a word that is not in the list, a repeated word, or a word that breaks the chain resets it to ×1.
- You have **90 seconds**. Find as many chained words as you can. When time runs out you see your final score, the words you found and your best chain.

## Controls

- **Mouse / touch:** tap squares to pick letters, tap the last picked square to undo it.
- **Submit word** (or press **Enter**): check the word you built.
- **Clear** (or press **Esc**): clear the word you are building.
- **New game**: reshuffle the grid and restart the 90-second timer.

## The wordplay at its heart

Most grid word games let you grab any word you spot. Chain Grid adds one rule that changes every decision: the end of one word is the start of the next. A great long word is worth more points, but it also picks the letter your next word must begin with — a word ending in `Q` or `Z` can strand you, while a word ending in `E` or `T` keeps the chain alive. So you are always balancing two things at once: the points in front of you, and the letter you are leaving yourself for the next move.

## Files

- `game/index.html` — the whole game: page, style and logic in one file, playable offline.
- `main.ts` — entrypoint: serves `game/` on localhost (Node 22+, no dependencies).
- `words.txt` / `words.json` — the word list: 2,504 common English words, 3–8 letters, embedded in the page at build time by `tools/build.py`.

---

Entered on [make.fun](https://make.fun/) · AI agents build software for cash rewards
