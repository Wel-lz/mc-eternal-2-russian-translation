Adds Russian (`ru_ru`) language files next to the existing `en_us.json` / `pt_br.json` in `overrides/kubejs/assets/*/lang/`.

## What is in it

- 25 new files: one `ru_ru.json` for every namespace that has an `en_us.json`. No existing file is modified.
- Each file has exactly the keys of its `en_us.json`, in the same order, with the same indentation and line endings, so the two can be compared line by line.
- 6,382 keys in total: 6,127 translated, 255 identical to English on purpose — image paths (95), values without words such as `???` or `0:15` (79), snake_case loot table ids like `special_reward` (19), and names (62): mod names used as chapter titles, player nicknames, code jokes, the Standard Galactic Alphabet lines.
- Made against `main` at `4e406b4`.

## How it was made

- Machine translation (Claude) under a fixed style guide, then checked by scripts: for every key the formatting codes (`&e`, `§7`, `<grad …>`) and placeholders match the English text, image lines are untouched, and every file parses as JSON.
- Item, block and mob names in the texts follow what the game itself shows in Russian: vanilla names and the Russian translations shipped by the mods.

## Things to know

- **Not play-tested yet.** These files come from a fan translation published at https://github.com/Wel-lz/mc-eternal-2-russian-translation. Its variant with English item names has been checked in game; the fully Russian variant, which these files are taken from, has only been checked by scripts so far.
- **Mods without a Russian translation.** Their items keep English names in game, while a quest text may call them by a Russian name. The resource pack from the repository above adds those names; it is optional and not part of this PR.
- **Hardcoded texts are not covered**: quest strings written directly in SNBT, advancement JSON and Pufferfish Skills. If #793–#795 move them into `en_us.json`, I can follow up with the Russian lines.
- `overrides/kubejs/data/daily_rewards/lang/` is left as it is (it has no `pt_br.json` either).

I am happy to change wording, split the PR, or keep the files in sync with later changes to `en_us.json`.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
