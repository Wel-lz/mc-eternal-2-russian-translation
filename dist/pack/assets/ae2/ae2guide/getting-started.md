---
navigation:
  title: Начало работы (1.20+)
  position: 10
---

<div class="notification is-info">
  Следующая информация относится только к Applied Energistics 2 в Minecraft 1.20 и новее.
</div>

# Начало работы

## Добываем начальные материалы)

<GameScene zoom="4" background="transparent">
  <ImportStructure src="assets/assemblies/meteor_interior.snbt" />
</GameScene>

Чтобы начать играть с Applied Energistics 2, сначала нужно найти [метеорит](ae2-mechanics/meteorites.md). Они встречаются довольно часто и оставляют в ландшафте огромные дыры, так что ты наверняка уже натыкался на один из них во время странствий.
Если нет, создай <ItemLink id="meteorite_compass" />, который указывает на ближайший <ItemLink id="mysterious_cube" />.

Найдя метеорит, прокопайся к его центру. Там ты найдёшь кластеры Certus Quartz, почки Certus Quartz, [budding-блоки Certus](items-blocks-machines/budding_certus.md) разных видов и Mysterious Cube в самом центре.

Добудь кластеры Certus Quartz и все блоки Certus Quartz, которые найдёшь. Budding-блоки Certus тоже можно подобрать, но без Silk Touch они ухудшатся на 1 уровень.

Не ломай Flawless Budding Certus: даже с Silk Touch они превратятся во Flawed Budding Certus, а восстановить их до flawless невозможно.

Также добудь Mysterious Cube в центре метеорита, чтобы получить все 4 пресса для Inscriber.

## Выращиваем Certus Quartz

<GameScene zoom="4" background="transparent">
<ImportStructure src="assets/assemblies/budding_certus_1.snbt" />
</GameScene>

Почки Certus Quartz вырастают на [budding-блоках Certus](items-blocks-machines/budding_certus.md), как аметист. Если сломать почку, которая ещё не
выросла, из неё выпадет один <ItemLink id="certus_quartz_dust" />, и Fortune на это не влияет. Если сломать полностью выросший кластер, выпадет четыре
<ItemLink id="certus_quartz_crystal" />, а Fortune увеличит это число.

Budding-блоков Certus 4 уровня: Flawless, Flawed, Chipped и Damaged.

<GameScene zoom="4" background="transparent">
<ImportStructure src="assets/assemblies/budding_blocks.snbt" />
<IsometricCamera yaw="195" pitch="30" />
</GameScene>

Каждый раз, когда почка вырастает на одну стадию, budding-блок может ухудшиться на один уровень и в конце концов превратиться в
обычный блок Certus Quartz. Их можно восстанавливать (и создавать новые budding-блоки), бросив budding-блок (или
блок Certus Quartz) в воду с одним или несколькими <ItemLink id="charged_certus_quartz_crystal" />.

<RecipeFor id="damaged_budding_quartz" />

Flawless Budding Certus не ухудшаются и бесконечно порождают certus. Однако их нельзя создать или перенести
киркой, даже с Silk Touch. (А вот с помощью [пространственного хранилища](ae2-mechanics/spatial-io.md) их *можно* перенести.)

Сами по себе почки Certus Quartz растут очень медленно. К счастью, <ItemLink id="growth_accelerator" /> многократно
ускоряет этот процесс, если поставить его рядом с budding-блоком. Построй несколько таких в первую очередь.

<GameScene zoom="4" background="transparent">
<ImportStructure src="assets/assemblies/budding_certus_2.snbt" />
<IsometricCamera yaw="195" pitch="30" />
</GameScene>

Если кварца не хватает ещё и на <ItemLink id="energy_acceptor" /> или <ItemLink id="vibration_chamber" />,
сделай <ItemLink id="crank" /> и приставь его к торцу ускорителя.

Автоматический сбор certus [описан здесь](example-setups/simple-certus-farm.md).

## Небольшое отступление о Fluix

Ещё один нужный материал — Fluix, с которым ты уже сталкивался при создании ускорителей роста. Его делают, бросая в воду заряженный certus, редстоун и незерский кварц. Автоматизировать это — «упражнение для читателя».

<ItemLink id="charger" /> нужен для получения <ItemLink id="charged_certus_quartz_crystal" />, если у тебя его ещё нет.

## Печатаем процессоры

Пока ты грабил метеорит, ты получил четыре «пресса» из Mysterious Cube. Они используются в <ItemLink id="inscriber" /> для создания трёх видов процессоров.

<ItemGrid>
  <ItemIcon id="silicon_press" />

  <ItemIcon id="logic_processor_press" />

  <ItemIcon id="calculation_processor_press" />

  <ItemIcon id="engineering_processor_press" />
</ItemGrid>

Inscriber — механизм со сторонами, как ванильная печь. Если вставлять предметы сверху или снизу, они попадают в верхний или нижний слот, а если сбоку или сзади — в центральный. Результат можно забирать сбоку или сзади.

Чтобы упростить автоматизацию с воронками (и, возможно, сократить лапшу из труб), Inscriber можно поворачивать с помощью <ItemLink id="certus_quartz_wrench" />.

Сделай по несколько процессоров каждого вида, чтобы подготовиться к следующему шагу — созданию совсем простой ME-системы. Автоматизировать производство процессоров — «упражнение для читателя».

## Matter Energy Tech: ME-сети и хранилище

### Что такое ME Storage?

Произносится «Эм-И» и расшифровывается как Matter Energy.

Matter Energy — главный компонент Applied Energistics 2. Это как мультиблочный сундук в версии безумного учёного,
и он может совершить революцию в твоём хранении. ME совершенно не похоже на другие системы хранения в Minecraft, и
к нему придётся привыкать, мыслить нестандартно; но когда освоишься, огромные объёмы хранилища в крошечном
пространстве и множество терминалов доступа окажутся лишь верхушкой айсберга того, что становится возможным.

### Что нужно знать для начала?

Во-первых, ME хранит предметы внутри других предметов — [Storage Cell](items-blocks-machines/storage_cells.md); их 5 уровней с всё
большей вместимостью. Чтобы пользоваться Storage Cell, его нужно поместить в <ItemLink id="chest" />
или в <ItemLink id="drive" />.

<ItemLink id="chest" /> показывает содержимое ячейки, как только она туда помещена, и
ты можешь класть в неё предметы и забирать их, как из <ItemLink id="minecraft:chest" />, только предметы
на самом деле хранятся в Storage Cell, а не в самом <ItemLink id="chest" />.

<ItemLink id="chest" /> — отличный способ познакомиться с концепцией ME, но чтобы по-настоящему
раскрыть её возможности, нужно построить [ME-сеть](ae2-mechanics/me-network-connections.md).

## Твоя первая ME-система

Теперь, когда у тебя есть все базовые материалы и механизмы Applied Energistics 2, можно построить первую ME-систему (Matter Energy). Она будет совсем простой: без автосоздания, без логистики, просто удобное хранилище с поиском.

<GameScene zoom="6" interactive={true}>
<ImportStructure src="assets/assemblies/tiny_me_system.snbt" />

</GameScene>

*   Список ингредиентов:
    * 1x <ItemLink id="drive" />
    * 1x <ItemLink id="terminal" /> или <ItemLink id="crafting_terminal" />
    * 1x <ItemLink id="energy_acceptor" />
    * Несколько [кабелей](items-blocks-machines/cables.md): стеклянных, покрытых или умных, но не плотных
    * Несколько [ячеек хранилища](items-blocks-machines/storage_cells.md), лучше на 4k — это хороший баланс
    вместимости и разнообразия типов (эффективнее было бы [разметить](items-blocks-machines/cell_workbench.md) смесь ячеек 4k и 1k, но эту сложность мы пока разбирать не будем)
---
1.  Поставь Drive.
2.  Energy Acceptor (как и несколько других [устройств](ae2-mechanics/devices.md) AE2) бывает в 2 режимах: кубом и плоским. Переключать их можно на верстаке. Если твой Energy Acceptor — куб, поставь его рядом с Drive. Если это плоский квадрат, поставь кабель на Drive и разместите акцептор на нём.
3.  Подведи энергию к Energy Acceptor по кабелю/трубе/кондуиту из твоего любимого мода на генерацию энергии.
4.  Поставь кабель поверх Drive (или иначе на уровне глаз) и установи на него Terminal или Crafting Terminal.
5.  Положи ячейки хранилища в Drive.
6.  Наслаждайся результатом.
7.  Поковыряйся в настройках терминала.
8.  Купайся в своём безграничном могуществе.
9.  Пойми, что в общей картине эта сеть довольно мала.

### Расширяем сеть

Итак, у тебя есть простое хранилище и доступ к нему. Это хорошее начало, но, скорее всего, захочется
автоматизировать какую-нибудь переработку.

Отличный пример: поставить <ItemLink id="export_bus" /> на верх печи, чтобы подавать туда руды,
а <ItemLink id="import_bus" />
на низ печи, чтобы забирать переплавленные руды.

<ItemLink id="export_bus" /> выводит предметы из сети в присоединённый
инвентарь, а <ItemLink id="import_bus" /> ввозит предметы из присоединённого инвентаря в
сеть.

### Преодолеваем ограничения

Скорее всего, ты уже подбираешься к 8 [устройствам](ae2-mechanics/devices.md), а когда их станет 9, придётся
заняться управлением [каналами](ae2-mechanics/channels.md). Многие устройства, но не все, требуют канал для
работы.

По умолчанию сеть поддерживает 8 каналов. Когда этот предел будет превышен, придётся добавить в сеть
<ItemLink id="controller" />, и это позволит сильно расширить сеть.
[Умные кабели](items-blocks-machines/cables.md) позволяют увидеть, как каналы распределены по сети. Активно пользуйся ими на старте, чтобы понять, как работают каналы, или если у тебя много редстоуна и светокамня.
