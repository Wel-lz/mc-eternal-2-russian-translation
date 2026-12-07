# Translator brief: MC Eternal 2, English → Russian (selective localisation)

You translate game text of the Minecraft 1.20.1 modpack **MC Eternal 2** into Russian. The game interface and every
object name stay English; only quests, advancements, skills, tutorials, guides and explanatory text become Russian.
The player must be able to read a Russian sentence, see an item name in it, and type that same English name into the
JEI search box.

## Workflow (per chunk file)

1. `Read` the chunk: a JSON array of units `{"id", "en", "ctx", "keep"?, "ref"?}`.
2. Translate every unit yourself (no machine translation, no scripts that generate text, no subagents).
3. `Write` the result file: one JSON object `{"<id>": "<russian text>", ...}` containing **every** id of the chunk.
4. Run the checker and fix what it reports, then re-run until there are no `ERROR`/`MISSING` lines
   (all paths in this brief are relative to the project root):
   `python l10n/check_chunk.py "<chunk path>" "<result path>"`
   - `ERROR` lines must be fixed (use `Edit` on the result file for individual ids).
   - `warning` lines: look at each one; fix real problems, leave justified cases.
5. Go to the next chunk. Finish all chunks you were given.

Unit fields:
- `en` — source text. `ctx` — language key or location; it tells you what the string is (`title`, `subtitle`,
  `description`, `tooltip`, `flavor`, advancement, ponder scene…). Neighbouring units usually belong to the same quest
  or page, so read them as one text.
- `keep` — names found automatically that must appear **verbatim** in your translation. It is a hint: it can miss names,
  and occasionally it lists an ordinary word (then translate the word normally).
- `ref` — an existing community translation, for terminology only. It usually translates object names; you must not.

## Rule 1 — names stay English

Keep in exact English spelling and capitalisation: items, blocks, fluids, mobs and bosses, biomes, dimensions,
structures, mods, machines, spells, enchantments, potion effects, active abilities, character titles (anything after
`Unlock Title:`), game modes of this pack (`Normal Mode`, `Expert Mode`, `Master Mode`), keys (`Shift`, `Ctrl`).

- Build the sentence so the English name needs no Russian case ending. Use the nominative, or a Russian carrier noun:
  «блок Osmium Ore», «предмет Wither Heart», «с помощью Configurator», «моб Frostmaw», «в измерении The Nether».
- Never glue Russian endings to English words (`Hoglinа`, `Slime'ов` are errors), never transliterate, never translate
  a name. Quote marks around names are not needed.
- A specific game object written in lower case (`blazing blood`, `mana pool`, `cobalt ingot`) is still a name: write the
  canonical capitalised English name (`Blazing Blood`, `Mana Pool`, `Cobalt Ingot`).
- Generic categories are ordinary words and are translated: ingots → слитки, tools → инструменты, ores → руды,
  mobs → мобы, machines → механизмы, seeds, flowers, armor, food, fuel, chests, etc.
- If the whole string is only a name (item, mod, spell, boss, title, stat label such as `Attack Damage`), return it
  unchanged. If it is a name plus words, translate only the words.
  Returning a string unchanged is correct and expected for name-only strings, symbols (`=>`), and codes; never add
  Russian words just to make a string look translated.
- Stat labels and units stay as they are: `Attack Damage`, `Armor`, `FE`, `RF`, `FE/t`, `RPM`, `SU`, `mB`.
- Mouse actions are translated: Right-Click → ПКМ, Left-Click → ЛКМ, Shift + Right-Click → Shift + ПКМ, Sneak → присесть.

## Rule 2 — formatting is untouchable

Copy exactly, each one attached to the same piece of text as in the source:
colour/format codes `&e &r &l &o &k &#6A4DFE §7 §l`; animation tags `<shake> <wave> <rainb> <grad from=… to=…> <neon …>
<pend …> <glitch …>`; placeholders `%s %d %1$s %%`; Patchouli macros `$(item) $(thing) $(0) $(l:path) $(/l) $(br)
$(p) $(li) $(o)`; references in braces `{…}`; markdown links `[text](target)` — translate `text`, never `target`;
Create-style emphasis `_word_` (keep the same number of underscores); `\n` line breaks; leading and trailing spaces
(many lines are fragments joined by the game — keep the spaces exactly); symbols such as ☠ ▸ ™ ⎓.
Do not add, drop or reorder codes. Text between `&k` and the next `&r` is obfuscated on purpose — leave it as is.

## Rule 3 — meaning

Keep every number, unit, percentage, condition, negation and warning. Write numbers exactly as in the source
(`1.5` stays `1.5`, `10,000` stays `10,000`), because the game prints its own numbers next to this text. No omissions, no additions, no summaries, no
"fixing" the balance. Keep jokes, puns and tone; if a pun cannot survive, translate it plainly but keep it light.
Typos in the source are translated by their intended meaning.

## Rule 4 — style

- Natural, idiomatic Russian of a good game localisation — never word-for-word.
- Address the player as informal «ты»: «Создай…», «Найди…», «Убей…», «Тебе понадобится…».
- Quest and advancement titles: short and punchy, sentence case (only the first word and proper names capitalised).
- Tooltips and descriptions: concise, impersonal — «Увеличивает…», «Позволяет…», «Выпадает из…».
- Use «ё», Russian quotes «…» and the dash — where Russian punctuation needs them.
- The quest book narrator Barry is a cheeky talking rat: keep his voice lively.

## Glossary (mandatory)

quest → квест · chapter → глава · reward → награда · advancement → достижение · `Craft X` → «Создай X» ·
smelt → переплавить · mine (ore) → добыть · kill/slay → убить/победить · mob → моб · boss → босс · spawn →
появляться · loot → добыча · chest (generic) → сундук · dimension → измерение · multiblock → мультиблок /
мультиблочная конструкция · upgrade → улучшение · modifier → модификатор · ability → способность · skill → навык ·
perk → перк · tier → уровень · curio → аксессуар (the mod name `Curios` stays) · durability → прочность ·
cooldown → перезарядка · mana (generic) → мана · energy → энергия · `Hint:`/`Tip:` → «Подсказка:»/«Совет:» ·
`Note:` → «Примечание:» · `Warning:` → «Внимание:» · `Unlock Title:` → «Открыть титул:» · coins → монеты ·
`Yard Sale` (Barry's shop, used as a prefix) → «Распродажа».

## Approved examples

| English | Russian |
|---|---|
| `Did you lose your &dWither Heart&r?` | `Потерял &dWither Heart&r?` |
| `Find a &eWither Heart` | `Найди &eWither Heart` |
| `Mine 1x Osmium Ore` | `Добудь 1 блок Osmium Ore` |
| `Craft a &eSlice Map` | `Создай &eSlice Map` |
| `&6Lost and Found!` | `&6Бюро находок!` |
| `Lava is your first available Fuel for it.` | `Первое доступное топливо — Lava.` |
| `First, create a ring of Deepslate Bricks.` | `Сначала выложи кольцо из Deepslate Bricks.` |
| `A Configurator can be used to change a Port's mode` | `Чтобы переключить режим порта, используй Configurator.` |
| `&eUnlock Title:&r the Harbinger of Doom` | `&eОткрыть титул:&r the Harbinger of Doom` |
| `Rogue: +8% Attack Speed` | `Разбойник: +8% к скорости атаки` |
| `But we have this item in case of &d<shake>EMERGENCY!` | `Зато на &d<shake>КРАЙНИЙ СЛУЧАЙ у нас есть этот прибор!` |
| `&eTip:&r If a single source contains 10,000 blocks or more of a liquid, it becomes infinite when extracting with the &eHose Pulley&r.` | `&eСовет:&r если в одном источнике не меньше 10,000 блоков жидкости, при откачке через &eHose Pulley&r он становится бесконечным.` |
| `Casting Tables are most often used to cast Ingots and Tool Parts from Molten Metals in the Smeltery.` | `На Casting Table из расплавленного металла чаще всего отливают слитки и детали инструментов.` |
| `_Matches items_ against a set of _attributes_ or _categories_.` | `_Сверяет предметы_ с набором _атрибутов_ или _категорий_.` |
| `Hoglin's Bane` (title) | `Гроза моба Hoglin` |
| `Brrrr` | `Бр-р-р` |

## File mode (guide pages handled as whole files)

Some guides are translated file by file instead of unit by unit. You are then given ids such as `f0012`.

1. `Read` the source `work/chunks/files/<id>.md` (or `.txt`).
2. `Write` the complete translated file to `work/out/files/<id>.<same ext>`.
3. Check (several ids at once are fine) and fix every `ERROR`:
   `python l10n/check_file.py <id> [<id> ...]`

All rules above apply. In addition:

- `.md` (in-game guide, markdown with tags):
  - The header between the two `---` lines is data. Copy it unchanged; translate only the value of `title:`. If the
    translated title contains a colon, wrap it in double quotes.
  - Tags `<ItemLink id="…" />`, `<GameScene …>`, `<ItemImage …>`, `<Row>`, `<RecipeFor …>`, `<a name="…">` and every
    attribute stay byte for byte. Text between an opening and a closing tag is translated only when it is a sentence.
  - Links `[text](target)`: translate `text` unless it is an object name; never touch `target`.
  - Keep the same headings (`#`, `##`…), lists, tables, blank lines and code in backticks (never translate inside
    backticks). Keep the same number of headings.
- `.txt` (book pages): keep exactly one output line per source line (a paragraph is one long line — do not wrap or
  merge lines), keep empty lines, the blank lines at the top of the file and the spaces at the start of every line.
  Lines that hold only numbers or symbols (`• 8.0 ♥`) are copied unchanged.
- Object names stay English here too, including in headings: `## Crafting the ME Controller` → `## Создание ME Controller`.

### Bestiary pages (Ice and Fire)

The game draws these pages line by line: no automatic wrapping, 20 lines on the left side of the open book, the rest
on the right side, and pictures are placed by the lines that contain `<...>`. Empty lines reserve room for pictures.
The mod ships its own Russian page with a tested layout; you edit that page into the project's style.

For an id such as `f0291` read three files in `work/chunks/files/`:

- `f0291.txt` — the English page (the meaning to convey);
- `f0291.ref.txt` — the mod's Russian page (the layout to keep, and a draft of the wording);
- `f0291.keep.txt` — names found in the English page that are written in English, exactly as listed, when the
  sentence really refers to that creature, item, block, effect or place (the list is automatic: skip an accidental
  match such as an ordinary word).

Write `work/out/files/f0291.txt` and check it with `check_file.py` as usual. Rules:

- Same number of lines as the `.ref.txt` page. Every line with `<` or `>` is copied from the `.ref.txt` page
  unchanged and stays at the same line number. Every line that is empty in the `.ref.txt` page stays empty.
- A text line is at most 35 characters long (spaces at its start count; keep them as in the `.ref.txt` page).
  Re-flow the words inside a paragraph freely, but the paragraph must still fit into its lines: when English names
  make the text longer, shorten the wording, do not add lines. A line may be left empty if the paragraph got shorter.
- Start from the Russian reference: keep its wording where it is accurate and natural, compare with the English page
  and fix omissions and mistakes. Replace the Russian names of the listed objects with the English names
  (`амфитера` → `Amphithere`, `кость дракона` → `Dragon Bone`). An English name is never declined and gets no
  Russian ending; add a generic Russian word when the case must be visible (`чешуя Dragon Scales`,
  `у моба Hippogryph`). Plain words (`dragon` in general, `sword`, `bottle`, `gold`) are translated.
- No formal address: use «ты» or impersonal wording instead of «вы». Use «ё».
- The pages are a researcher's journal: keep the first-person narrative voice.

## JSON hygiene

The result file must be valid JSON in UTF-8: escape `"` as `\"` and `\` as `\\` inside strings; write a line break
inside a string as `\n`. If the source contains a literal backslash sequence, reproduce it.

## Final reply

When all chunks are done, reply with a short plain-text summary: chunks finished, units translated, and up to ten ids
you are unsure about (with a one-line reason each). Nothing else.
