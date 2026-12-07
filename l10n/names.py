"""Protected names: display names of game objects and mods that must stay English inside Russian text."""
import re
import tomllib

from classify import NAME_KEY

NAME_TYPES = re.compile(r'^(?:item|block|entity|fluid|fluid_type|biome|enchantment|effect|potion|dimension|spell|action|'
                        r'school|material|modifier|upgrade|title|titles|structure|itemGroup|item_group)\.')
FORMAT = re.compile(r'§.|&[0-9a-fk-or]|&#[0-9A-Fa-f]{6}')


def clean(value):
    return FORMAT.sub('', value).strip()


def build(sources):
    """Return (names, lower) where names is a set of verbatim display names."""
    names = set()
    for key, value in sources.en.items():
        if NAME_KEY.match(key) and NAME_TYPES.match(key):
            v = clean(value)
            if 2 <= len(v) <= 60 and re.search('[A-Za-z]', v) and '%' not in v and '\n' not in v:
                names.add(v)
    for jar, nested, path, data in sources.blobs('META-INF/mods.toml'):
        try:
            toml = tomllib.loads(data.decode('utf-8-sig'))
        except (tomllib.TOMLDecodeError, UnicodeError):
            continue
        for mod in toml.get('mods', []):
            name = mod.get('displayName')
            if isinstance(name, str) and 2 <= len(name) <= 50 and not name.startswith('${'):
                names.add(name.strip())
    names.update({'Barry', 'MC Eternal 2', 'MC Eternal', 'Quest Book', 'Discord', 'JEI', 'The Nether', 'The End',
                  'The Overworld', 'Minecraft', 'Curios', 'KubeJS', 'FTB Quests'})
    return names


COMMON = set('''a an the of and or to in on at for with by from as is are be it this that these those you your i we they he she
all any some no not more most less many much few one two three four five six seven eight nine ten first second third next
new old big small large great good bad best better light dark hot cold fast slow high low deep long short full empty open
closed up down left right top bottom front back side inside outside here there now then when while if else but so than
get make use take give find kill mine craft build place break create obtain collect gather explore enter leave reach
item items block blocks player players mob mobs entity entities tool tools weapon weapons armor food water fire air earth
stone wood iron gold diamond time day night world level power energy magic mana spell spells book books key keys door
map chest heart soul life death health damage speed range chance bonus effect effects experience craft crafting trade
home base start end begin finish complete done ready welcome hello thanks please note tip hint warning info tutorial
quest quests reward rewards task tasks chapter title unlock locked hidden secret final true false yes no on off auto
red blue green yellow white black gray grey orange purple pink brown cyan lime magenta sun moon star sky sea ocean
river lake forest desert mountain cave cavern hill island beach snow ice rain storm wind cloud
man woman king queen lord lady master hunter warrior mage wizard witch priest smith farmer miner fisher
head body arm leg hand foot eye ear mouth nose tooth bone blood skin wing tail horn claw
will can may must should would could shall might do does did has have had was were been being
nothing something anything everything nobody somebody anybody everybody other another each every both either neither
upgrade machine generator storage network system portal altar ritual shrine temple tower dungeon castle village city
boss bosses legend legendary ancient eternal infinite ultimate supreme advanced basic simple improved reinforced
hard easy normal expert mode difficulty progress progression stage tier rank class type kind sort part piece set
shift click right-click left-click sneak jump sprint attack hold press release drop pick throw eat drink sleep
passive active ability abilities skill skills perk perks trait traits stat stats attribute attributes
experience charge fuel heat steam pressure speed stress rotation flux'''.split())


def find(text, names, lower_index=None):
    """Find protected names used in text. Returns the list of verbatim names (longest matches first)."""
    plain = clean(text) if ('§' in text or '&' in text) else text
    words = list(re.finditer(r"[A-Za-z][\w'’-]*", plain))
    found = []
    i = 0
    while i < len(words):
        hit = None
        for n in range(min(6, len(words) - i), 0, -1):
            cand = plain[words[i].start():words[i + n - 1].end()]
            if cand in names:
                if n == 1:
                    w = cand.lower()
                    if w in COMMON or len(cand) < 4 or not cand[0].isupper():
                        continue
                    # Sentence-initial single words are usually ordinary English.
                    before = plain[:words[i].start()].rstrip()
                    if not before or before[-1] in '.!?:\n':
                        continue
                hit = (cand, n)
                break
        if hit:
            found.append(hit[0])
            i += hit[1]
        else:
            i += 1
    return list(dict.fromkeys(found))


class Names:
    def __init__(self, sources):
        self.names = build(sources)
        self.lower = {n.casefold() for n in self.names}
        self.loose = {}
        for n in self.names:
            w = re.findall(r"[a-z][\w'’-]*", n.casefold())
            if w:
                self.loose.setdefault(w[0], set()).add(' '.join(w))

    def is_name(self, value):
        return clean(value).casefold() in self.lower

    def find(self, text):
        return find(text, self.names)

    def mentions(self, text):
        """Loose, case-insensitive check used to gate reuse of third-party Russian translations."""
        words = re.findall(r"[a-z][\w'’-]*", clean(text).casefold())
        for i, w in enumerate(words):
            cands = self.loose.get(w)
            if not cands:
                continue
            for n in range(min(6, len(words) - i), 0, -1):
                cand = ' '.join(words[i:i + n])
                if cand in cands and (n > 1 or (len(w) >= 4 and w not in COMMON)):
                    return True
        return False
