"""Decide which language keys carry translatable explanatory text (and which class they belong to).

The rule set is deliberately conservative: a key that is not matched stays English.
Names of items, blocks, entities, effects, enchantments, spells, titles and all UI strings are never matched.
"""
import re

# Plain object names: <type>.<namespace>.<id>
NAME_KEY = re.compile(
    r'^(?:item|block|entity|fluid|fluid_type|biome|enchantment|effect|potion|itemGroup|item_group|creativetab|container|'
    r'dimension|painting|attribute|stat|spell|school|title|titles|trim_material|trim_pattern|instrument|action|'
    r'curios|slot|upgrade|material|modifier|stat_type|tool_stat|villager|profession|structure|key|keybind|category|'
    r'subtitles|subtitle|sound|death|tag|gamerule)\.[^.]+\.[^.]+$')

# Segments that mark interface/technical strings anywhere in a key.
UI_SEGMENT = re.compile(
    r'(?:^|\.)(?:gui|screen|screens|midnightconfig|config|configuration|configgui|cloth|autoconfig|options?|settings?|command|commands|'
    r'key|keys|keybind|keybinds|controls|button|buttons|menu|hud|overlay|jade|waila|top|wthit|emi|rei|debug|argument|'
    r'permission|narrator|narration|chat|subtitles?|sounds?|death|container|itemGroup|creativetab|widget|editor|'
    r'error|errors|log|telemetry|gamerule|toast|tab|tabs|filter|search|sort|mode|modes|status|state|side|unit|units|'
    r'time|energy|fluid_tank|network|packet|client|server|update|version|compat|integration|category|categories)(?:\.|$)')

UI_FIRST = re.compile(
    r'^(?:ftbquests|ftbfiltersystem|exception|zerocore:debugTool|selectWorld|dataPack|datapackFailure|optimizeWorld|resourcePack|sodiumdynamiclights|sidebar_button|matcher|enum|com\.ldtteam|fancymenu|drippyloadingscreen|sodium|embeddium|oculus|iris|modernfix|fc|ftbchunks|ftbteams\w*|ftblibrary|ftbxmodcompat|'
    r'ftbultimine|ftbessentials|framework_config|text|mco|realms|xaero\w*|controlling|controllable|configured|forge|fml|'
    r'jei|journeymap|betterf3|entityculling|ferritecore|structurize|multipiston|blockui|sounds|ua|controls|'
    r'neoforge|curios|polymorph|craftingtweaks|inventoryhud|itemphysic|mousetweaks|patchouli|modonomicon|ponder|flywheel|'
    r'catnip|registrate|architectury|geckolib|cofh_core|kubejs|probejs|crafttweaker|emi|rei|lootr|waystones|carryon|'
    r'trashslot|toastcontrol|nochatreports|spark|observable|ae2wtlib|simplebackups|fastquit|entityjs|voicechat|dynamiclights)\.')

# Suffix stems that mark explanatory text attached to an object key (item.<ns>.<id>.<suffix>).
EXPLAIN = (r'(?:desc|description|descriptions|tooltip|tooltips|info|lore|flavor|flavour|flavor_text|hint|hints|jei_desc|jei_info|'
           r'usage|summary|guide|help|shift|extended|details?|behaviou?r|condition|control|action|fluid_effect|encyclopedia|'
           r'skull_encyclopedia|armor|ranged|ammo|text|explanation|note|notes|lines?|story|quote)')
OBJECT_EXPLAIN = re.compile(
    r'^(?:item|block|entity|fluid|enchantment|effect|attribute|spell|modifier|material|tool_stat|upgrade|curio|trinket|'
    r'skill|refinement|perk|ability|relic|species|serum|ritual|familiar|spirit|rune|augment|module|charm|artifact|'
    r'accessory|potion|food|bee|pet|mount|rat|golem|aspect|operator|parttype|valuetype)\.[^.]+\.'
    r'(?:.*\.)?(?:[a-z_]*' + EXPLAIN + r'[_.]?\d*[a-z]?|' + EXPLAIN + r'\.[^.]+)$', re.I)

EXPLAIN_FIRST = re.compile(r'^(?:tooltip|tooltips|description|desc|lore|hint|hints|tip|tips|flavor|flavour|info|guide_text)\.')

PONDER = re.compile(r'(?:^|\.)ponder\.')
BOOK = re.compile(
    r'^(?:botania\.(?:entry|page|category|landing|tagline|challenge|challengelevel|nei|tutorial)'
    r'|botania\.(?:brew|corporea\.status|lexicon)\b'
    r'|hexcasting\.(?:entry|page|category|landing|subtitle)|hexcasting\.tooltip\.lens'
    r'|ars_nouveau\.(?:page\d*|section|landing_text|worn_notebook|spell_books|glyph_desc|familiar_desc|ritual_desc|enchanting_desc)'
    r'|ars_\w+\.(?:page\d*|glyph_desc|ritual_desc|familiar_desc)|arsdelight\.patchouli|page\.'
    r'|book\.|info_book\.|guide\.|guideapi_vp\.|manual\.|lexicon\.|bestiary\.|codex\.|journal\.|entry\.'
    r'|the_bumblezone\.[^.]+\.description$'
    r'|pneumaticcraft\.(?:gui\.tab\.info|armor\.upgrade\.[^.]+\.desc|message\.misc|manual)'
    r'|patchouli\.[^.]+\.(?:entry|page|category)'
    r'|[a-z_0-9]+\.(?:patchouli|guide_book|guidebook|book|manual|lexicon|bestiary|codex)\.)')

SKILL = re.compile(
    r'^(?:skill\.[^.]+\.[^.]+(?:\.desc)?$|refinement\.[^.]+\.[^.]+\.desc$'
    r'|tombstone\.perk\.|tombstone\.(?:item|block|enchantment|effect|ritual)\.[^.]+\.(?:desc|use|info|tooltip|details?)\d*$'
    r'|tooltip\.relics\..*\.(?:description|desc)$|puffish_skills\.(?!gui|command|key)'
    r'|com\.minecolonies\.research\.|minecolonies\.quests\.'
    r'|text\.vampirism\.(?:skill|task)|task\.vampirism\.|vampirism\.(?:skill|task)'
    r'|titles\.(?:condition|description|unlock)|title\.[^.]+\..*\.(?:desc|description|condition|unlock|flavor)$)')

STORY = re.compile(r'^(?:message|lore|page|story|dialog|dialogue|note|notes|letter|journal)\.(?:mce2?|modpack|kubejs)\.|^aquaculture\.message')

# Explanations found by the residual report (l10n/residual.py): guides, tutorials and item explanations whose keys do
# not follow the usual <type>.<mod>.<id>.<suffix> shape.
EXTRA_TIP = re.compile(
    r'^(?:tombstone\.compendium\.'
    r'|tombstone\.(?:item|block|enchantment|effect|ritual)\.[^.]+\.(?:desc|use|info|tooltip|details?)\w*$'
    r'|com\.minecolonies\.(?:coremod|core)\.(?:info|progress|entity\.citizen|ai|questobjectives|item|job|jei)\.'
    r'|tutorial\.|ability\.aquamirae\.|bountiful\.(?:decree|bounty)\.'
    r'|jei\.(?:info|enderio|compactmachines|tconstruct)\.(?!.*error)|farmersdelight\.jei\.'
    r'|tipsmod\.tip\.(?!no_tips)|jei\.occultism\.ingredient\.)')
# Lore pages stored next to an item name: every line is story text, whatever its length.
EXTRA_LORE = re.compile(r'^item\.irons_spellbooks\.archevoker_log\.')
EXTRA_SKILL = re.compile(r'^com\.minecolonies\.coremod\.research\.')
ADV_KEY = re.compile(r'^(?:advancements?\.(?!toast\.|progress\.)[a-z_0-9]+\..+|bountiful\.advancement\..+)$')
ADV_SUFFIX = re.compile(r'\.(?:title|desc|descr|description)$')
EXPLAIN_ANY = re.compile(r'\.(?:tooltip|tooltips|desc|description|lore|flavor|flavour|hint|hints|summary)(?:[._]|\d*$)')


def classify(key, value):
    """Return a class name for a translatable key, or None to leave the string English."""
    if not isinstance(value, str) or not re.search(r'[A-Za-z]{2}', value):
        return None
    if STORY.match(key):
        return 'story'
    if PONDER.search(key):
        return 'ponder'
    if SKILL.match(key):
        return 'skill'
    if BOOK.match(key):
        return 'book'
    words = len(re.findall(r"[A-Za-z][A-Za-z'’-]+", value))
    if EXTRA_LORE.match(key):
        return 'tip'
    if EXTRA_SKILL.match(key):
        return 'skill' if words >= 3 else None
    if EXTRA_TIP.match(key):
        return 'tip' if words >= 3 else None
    if ADV_KEY.match(key):
        return 'adv' if words >= 5 or (words >= 2 and ADV_SUFFIX.search(key)) else None
    if NAME_KEY.match(key):
        return None
    if UI_FIRST.match(key):
        return None
    if OBJECT_EXPLAIN.match(key):
        if key.startswith(('item.minecraft.', 'block.minecraft.', 'entity.minecraft.')):
            return None
        return 'tip' if words >= 3 else None      # one- and two-word values are labels, not explanations
    if UI_SEGMENT.search(key):
        return None
    if EXPLAIN_FIRST.match(key):
        return 'tip' if words >= 4 or (words == 3 and value.rstrip()[-1:] in '.!?') else None
    if EXPLAIN_ANY.search(key) and words >= 5:
        return 'tip'
    return None
