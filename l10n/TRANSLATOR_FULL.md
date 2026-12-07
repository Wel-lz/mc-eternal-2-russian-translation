# Translator brief: MC Eternal 2, English → Russian (full localisation)

You translate game text of the Minecraft 1.20.1 modpack **MC Eternal 2** into Russian for the **full** variant: the game
runs in Russian (`ru_ru`), so item, block and mob names, the interface and all texts are Russian. (The project also has
a selective variant where names stay English; its brief is `TRANSLATOR.md` and does not apply to you.)

All paths in this brief are relative to the project root.

## Workflow (per chunk file)

1. `Read` the chunk: a JSON array of units `{"id", "en", "ctx", "ru"?, "gloss"?, "keep"?}`.
2. Translate every unit yourself (no machine translation, no scripts that generate text, no subagents).
3. `Write` the result file: one JSON object `{"<id>": "<russian text>", ...}` containing **every** id of the chunk.
4. Run the checker, fix what it reports and re-run until there are no `ERROR`/`MISSING` lines:
   `python l10n/check_chunk.py --full "<chunk path>" "<result path>"`
   - `ERROR` lines must be fixed (use `Edit` on the result file for individual ids).
   - `warning` lines: look at each one; fix real problems, leave justified cases.
5. Go to the next chunk. Finish all chunks you were given.

Unit fields:
- `en` — the English source. `ctx` — the language key or location; it tells you what the string is.
- `gloss` — object names found in the text with their **established Russian names** (taken from Minecraft itself and
  from the mods' own translations). These Russian names are mandatory: use them, declined and agreed as Russian grammar
  requires. The checker reports an `ERROR` when a `gloss` name is still English in your text. The list is automatic: it
  can miss names, and now and then it lists an ordinary word (then just translate the sentence normally). An English
  word with several meanings can get the wrong Russian word (`Conduit` of a tech mod is «проводник», not the vanilla
  «Морской источник»; `Lead` the metal is «свинец», not «поводок»): then use the right word for the context.
- `keep` — names that stay English verbatim (mod names, character titles). If a `keep` word is clearly an ordinary
  word in this text and not a mod or a title, translate it.
- `ru` — only in rework chunks, see “Rework” below.

## What stays English

- Names of mods and programs: Create, Mekanism, Botania, Applied Energistics 2, Tinkers' Construct, JEI, Discord…
- Character titles (anything after `Unlock Title:`, e.g. `the Harbinger of Doom`) and everything listed in `keep`.
- Keyboard keys and mouse buttons written as keys: `Shift`, `Ctrl`, `Alt`, `Tab`. Mouse actions are translated:
  Right-Click → ПКМ, Left-Click → ЛКМ, Shift + Right-Click → Shift + ПКМ, Sneak → присесть.
- Units and abbreviations: `FE`, `RF`, `FE/t`, `mB`, `RPM`, `SU`, `EMC`, `AE`, `HP`. (`XP` → «опыт», ticks → такты,
  blocks → блоки, hearts → сердца.)
- Technical strings: ids (`minecraft:stone`), language keys, file paths, command names and syntax (`/home <name>`),
  option identifiers (`maxEnergy`, `enable_feature`), NBT. If the whole string is technical, return it unchanged.

Everything else is Russian. Never glue Russian endings to an English word and never leave an English object name
“because it looks like a term”: translate it or transliterate it.

## Names (chunks `name_*`)

Each unit is a display name: of a block, item, mob, effect, enchantment, spell, biome, structure, creative tab
(`itemGroup.`), key binding (`key.`), item tag (`tag.`), sound subtitle (`subtitles.`), death message (`death.`),
statistic and so on — see `ctx`.

- Minecraft style: only the first word is capitalised («Дубовые доски», «Алмазный меч», «Зелье ночного зрения»);
  proper names keep their capitals («Меч Эндера»).
- Follow the official Russian Minecraft terminology. Typical words: Ingot → слиток, Nugget → самородок, Dust → пыль,
  Gear → шестерня, Plate → пластина, Rod → стержень, Ore → руда, Raw Iron/Copper/Gold → рудное железо / рудная медь
  / рудное золото (Block of Raw Iron → блок рудного железа), Block of X → блок X (род. падеж), Bucket → ведро, Spawn Egg → яйцо призыва, Sapling → саженец, Leaves → листва, Log → бревно, Wood →
  древесина, Stripped → обтёсанный, Planks → доски, Slab → плита, Stairs → ступени, Wall → ограда, Fence → забор,
  Fence Gate → калитка, Door → дверь, Trapdoor → люк, Button → кнопка, Pressure Plate → нажимная плита, Sign →
  табличка, Boat → лодка, Shard → осколок, Seeds → семена, Helmet/Chestplate/Leggings/Boots → шлем/нагрудник/
  поножи/ботинки, Sword/Pickaxe/Axe/Shovel/Hoe → меч/кирка/топор/лопата/мотыга, Bow → лук, Crossbow → арбалет,
  Staff → посох, Wand → жезл, Scroll → свиток, Potion → зелье, Splash/Lingering Potion → взрывное/туманное зелье,
  Upgrade → улучшение, Molten X → расплавленный X, Nether → Незер, End → Энд, Redstone → редстоун, Netherite →
  незерит, Enderman → эндермен, Creeper → крипер, Piglin → пиглин,
  Crafting Table → верстак, Furnace → печь, Chest → сундук, Hopper → воронка, Anvil → наковальня, Spawner →
  рассадник, Smeltery → плавильня, Polished → полированный, Chiseled → резной, Cut → пиленый, Smooth → гладкий,
  Cracked → потрескавшийся, Mossy → замшелый, Terracotta → терракота, Concrete → бетон, Deepslate → глубинный
  сланец, Blackstone → чернит.
- The names this game version (1.20.1) shows are the standard, even where you remember another official or
  traditional translation: Wither (boss) → визер, Wither Skeleton → визер-скелет, Wither (effect) → иссушение,
  Villager → крестьянин (Zombie Villager → зомби-крестьянин), Blaze → всполох, Blaze Rod → огненный стержень,
  Enchanted Book → чародейская книга, Enchanting Table → чародейский стол, Ender Chest → эндер-сундук, Tripwire
  Hook → крюк, Evoker → заклинатель, Dispenser → раздатчик, Monster Spawner → рассадник монстров, End Portal →
  портал Энда. A `gloss` value is such a name: do not replace it with a synonym from memory. Depart from `gloss`
  only when the English word plainly means something else in this sentence.
- `gloss` gives the Russian name of a part of the name in the nominative: build the full name around it and make the
  words agree in gender, number and case (`Angry Oak Planks` + «Дубовые доски» → «Злые дубовые доски»;
  `Block of Osmium` → «Блок осмия»).
- Families of names (the same pattern with different woods, colours, metals) must be translated with the same pattern
  and the same words. The same English word → the same Russian word throughout your chunks.
- Invented proper names of bosses, characters and places are transliterated or translated by meaning, as a good game
  localiser would do; do not leave them in Latin letters.
- A name that is a brand, an abbreviation or a mod name (`AE2`, `JEI`) is returned unchanged.
- Sound subtitles (`subtitles.`) follow the vanilla pattern: «Свинья хрюкает», «Дверь скрипит», «Зомби стонет».
- Death messages (`death.`) follow the vanilla pattern, placeholders in the same roles: `%1$s was slain by %2$s` →
  `%1$s был убит %2$s`.
- Key bindings (`key.`) and buttons: infinitive or noun, as in the vanilla controls screen («Открыть рюкзак»).
- Tags (`tag.`): plural noun phrase («Железные слитки», «Руды»).

## Interface (chunks `ui_*`)

Buttons, labels, settings, messages, config tooltips, command feedback and short texts that were not part of the
selective variant.

- Concise standard interface Russian. Buttons and actions: infinitive («Сохранить», «Отмена», «Удалить»). States:
  «Вкл.» / «Выкл.», «Да» / «Нет». Labels: noun phrases without a full stop. Capitalise only the first word.
- Tooltips and option descriptions: impersonal («Определяет, …», «Если включено, …», «Количество …»). When a
  system message or a setting has to address the player, use «вы» in lower case, as the vanilla interface does.
  Quest, guide and story texts (keys with `quest`, `book`, `entry`, `page`, `lore`, `dialog`) address the player as
  informal «ты».
- Short strings are often fragments joined by the game: keep leading and trailing spaces, punctuation and the case
  form that fits the likely sentence. Look at `ctx` and at the neighbouring units.
- Keep the meaning exact: numbers, units, conditions, negations and warnings. No omissions, no additions.

## Rework (chunks `rework_*`)

These texts were already translated for the selective variant, where every object name was deliberately kept English
and the sentences were built around undeclined English names. `ru` is that translation. Produce the final text of the
full variant:

- Replace every English object name with its Russian name: from `gloss` when it is listed; otherwise translate the
  name yourself in line with Minecraft terminology. Decline it and rebuild the phrase so it reads naturally: drop
  carrier words that existed only to avoid declension («блок Osmium Ore» → «осмиевая руда», «с помощью Configurator»
  → «с помощью конфигуратора», «моб Frostmaw» → the Russian name of the mob).
- Inside a sentence an object name is written in lower case («создай сердце иссушителя»), unless it is a proper name
  (a boss, a character, a place) or stands at the beginning. A string that consists only of a name is written as a
  name: first letter capital.
- Stat labels are translated with the vanilla attribute names: Attack Damage → урон, Attack Speed → скорость атаки,
  Armor → броня, Armor Toughness → твёрдость брони, Max Health → максимальное здоровье, Movement Speed → скорость,
  Knockback Resistance → сопротивление отбрасыванию, Luck → удача.
- Names in `keep`, mod names, titles, keys and units stay English (see “What stays English”).
- Keep the rest of `ru` — wording, tone, address «ты», jokes — unless it contradicts `en` (then fix it by `en`).
  Do not retranslate what is already good.
- Formatting must match `en` exactly (the checker compares with `en`).

Example: `en` “Craft a &eSlice Map&r using a Configurator”, `ru` “Создай &eSlice Map&r с помощью Configurator”,
`gloss` {"Slice Map": "Карта срезов", "Configurator": "Конфигуратор"} → “Создай &eкарту срезов&r с помощью
конфигуратора”.

## Formatting is untouchable (all chunks)

Copy exactly, each one attached to the same piece of text as in the source: colour/format codes
`&e &r &l &o &k &#6A4DFE §7 §l`; animation tags `<shake> <wave> <rainb> <grad from=… to=…>`; placeholders
`%s %d %1$s %%`; Patchouli macros `$(item) $(thing) $(0) $(l:path) $(/l) $(br) $(p) $(li)`; references in braces
`{…}`; markdown links `[text](target)` — translate `text`, never `target`; Create-style emphasis `_word_` (same
number of underscores); `\n` line breaks; leading and trailing spaces; symbols such as ☠ ▸ ™ ⎓.
Do not add, drop or reorder codes. Placeholders may move inside the sentence, but each must stay. Text between `&k`
and the next `&r` is obfuscated on purpose — leave it as is. Write numbers exactly as in the source (`1.5`, `10,000`).

## Style

Natural, idiomatic Russian of a good game localisation, never word-for-word. Use «ё», Russian quotes «…» and the
dash —. Glossary: quest → квест, chapter → глава, reward → награда, advancement → достижение, smelt → переплавить,
mob → моб, boss → босс, spawn → появляться, loot → добыча, dimension → измерение, multiblock → мультиблок,
upgrade → улучшение, modifier → модификатор, ability → способность, skill → навык, perk → перк, tier → уровень,
curio → аксессуар, durability → прочность, cooldown → перезарядка, mana → мана, energy → энергия,
enchantment → зачарование, inventory → инвентарь, recipe → рецепт, config → настройки, `Hint:`/`Tip:` →
«Подсказка:»/«Совет:», `Note:` → «Примечание:», `Warning:` → «Внимание:», `Unlock Title:` → «Открыть титул:».

## File mode (whole pages, ids such as `f0012`)

For each id read in `work/full/chunks/files/`: `<id>.md` or `<id>.txt` (English page), `<id>.ru.md` / `<id>.ru.txt`
(the selective translation, where object names are English) and `<id>.gloss.json` (`gloss`: English name → Russian
name; `keep`: names that stay English). Write the complete page to `work/full/out/files/<id>.<same ext>` and check:
`python l10n/check_file.py --full <id> [<id> ...]`

Start from the `.ru` page and apply the “Rework” rules: Russian object names from `gloss`, declined; natural phrases.
In addition:
- `.md`: the header between the two `---` lines is data — copy it from the English page unchanged except the value of
  `title:` (translated; wrap it in double quotes if it contains a colon). Tags (`<ItemLink id="…" />`,
  `<GameScene …>`, `<Row>`, `<RecipeFor …>`, `<a name="…">`) and their attributes stay byte for byte. Links
  `[text](target)`: `text` becomes Russian, `target` is untouched. Same headings, lists, tables, blank lines; never
  translate inside backticks.
- `.txt`: exactly one output line per source line, the same empty lines and leading spaces.
- If there is no `.ru` page, translate the English page from scratch by the same rules.

## Review (chunks `fix_*`)

Units that were translated earlier and flagged by an automatic check. Each has `en`, the current translation `ru` and
`why` (what looked wrong). Decide for every unit and return the final text — the corrected one, or `ru` unchanged if
it is already right:

- `single word forced to stay English` — an ordinary word was mistaken for a mod name or a title and left English
  inside a Russian name («Сапфировый Scholar»). Translate it («Сапфировый учёный»), unless it really is the name of a
  mod, a program or a brand.
- `mod name translated` — the English text mentions a mod by its full name and the translation turned it into
  Russian words. Put the mod name back in English.
- `unchanged` / `Latin left` — the translation is identical to the English text or keeps Latin words. This is right
  for mod names, brands, people's names and nicknames, music titles and authors, Latin species names, technical
  identifiers, code, commands and key names. It is wrong for anything a player reads as ordinary text or as the name
  of an item, a block, a mob, an effect or a setting: translate that.
- `game name not used: in the game X is «Y»` — the English text mentions the object X, the game itself calls it «Y»
  (the mod's own or the vanilla Russian name), and the translation calls it something else, so the player would not
  recognise it. Rewrite the mention with the game's name, declined, in lower case inside a sentence («житель» →
  «крестьянин», «ифрит» → «всполох», «зачарованная книга» → «чародейская книга»). In a compound name of another
  object build on the game's name («Блок необработанного серебра» → «Блок рудного серебра» when Raw Silver is
  «Рудное серебро»). Keep the current text when the English words do not refer to that object here (an ordinary
  word, a part of a longer name of something else, a mod name), when «Y» is obviously a mistake of the mod's own
  translation (a different object, garbled text), or when the current text already contains the game's name in
  another grammatical form. Change nothing else in the text.

## JSON hygiene

The result file must be valid JSON in UTF-8: escape `"` as `\"` and `\` as `\\` inside strings; write a line break
inside a string as `\n`. If the source contains a literal backslash sequence, reproduce it.

## Final reply

When all chunks are done, reply with a short plain-text summary: chunks finished, units translated, and up to ten ids
you are unsure about (with a one-line reason each). Nothing else.
