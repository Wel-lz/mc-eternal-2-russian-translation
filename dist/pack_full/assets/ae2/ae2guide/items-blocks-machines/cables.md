---
navigation:
  parent: items-blocks-machines/items-blocks-machines-index.md
  title: Кабели
  icon: fluix_glass_cable
  position: 110
categories:
- network infrastructure
item_ids:
- ae2:white_glass_cable
- ae2:orange_glass_cable
- ae2:magenta_glass_cable
- ae2:light_blue_glass_cable
- ae2:yellow_glass_cable
- ae2:lime_glass_cable
- ae2:pink_glass_cable
- ae2:gray_glass_cable
- ae2:light_gray_glass_cable
- ae2:cyan_glass_cable
- ae2:purple_glass_cable
- ae2:blue_glass_cable
- ae2:brown_glass_cable
- ae2:green_glass_cable
- ae2:red_glass_cable
- ae2:black_glass_cable
- ae2:fluix_glass_cable
- ae2:white_covered_cable
- ae2:orange_covered_cable
- ae2:magenta_covered_cable
- ae2:light_blue_covered_cable
- ae2:yellow_covered_cable
- ae2:lime_covered_cable
- ae2:pink_covered_cable
- ae2:gray_covered_cable
- ae2:light_gray_covered_cable
- ae2:cyan_covered_cable
- ae2:purple_covered_cable
- ae2:blue_covered_cable
- ae2:brown_covered_cable
- ae2:green_covered_cable
- ae2:red_covered_cable
- ae2:black_covered_cable
- ae2:fluix_covered_cable
- ae2:white_covered_dense_cable
- ae2:orange_covered_dense_cable
- ae2:magenta_covered_dense_cable
- ae2:light_blue_covered_dense_cable
- ae2:yellow_covered_dense_cable
- ae2:lime_covered_dense_cable
- ae2:pink_covered_dense_cable
- ae2:gray_covered_dense_cable
- ae2:light_gray_covered_dense_cable
- ae2:cyan_covered_dense_cable
- ae2:purple_covered_dense_cable
- ae2:blue_covered_dense_cable
- ae2:brown_covered_dense_cable
- ae2:green_covered_dense_cable
- ae2:red_covered_dense_cable
- ae2:black_covered_dense_cable
- ae2:fluix_covered_dense_cable
- ae2:white_smart_cable
- ae2:orange_smart_cable
- ae2:magenta_smart_cable
- ae2:light_blue_smart_cable
- ae2:yellow_smart_cable
- ae2:lime_smart_cable
- ae2:pink_smart_cable
- ae2:gray_smart_cable
- ae2:light_gray_smart_cable
- ae2:cyan_smart_cable
- ae2:purple_smart_cable
- ae2:blue_smart_cable
- ae2:brown_smart_cable
- ae2:green_smart_cable
- ae2:red_smart_cable
- ae2:black_smart_cable
- ae2:fluix_smart_cable
- ae2:white_smart_dense_cable
- ae2:orange_smart_dense_cable
- ae2:magenta_smart_dense_cable
- ae2:light_blue_smart_dense_cable
- ae2:yellow_smart_dense_cable
- ae2:lime_smart_dense_cable
- ae2:pink_smart_dense_cable
- ae2:gray_smart_dense_cable
- ae2:light_gray_smart_dense_cable
- ae2:cyan_smart_dense_cable
- ae2:purple_smart_dense_cable
- ae2:blue_smart_dense_cable
- ae2:brown_smart_dense_cable
- ae2:green_smart_dense_cable
- ae2:red_smart_dense_cable
- ae2:black_smart_dense_cable
- ae2:fluix_smart_dense_cable
---

# Кабели

<GameScene zoom="3" background="transparent">
  <ImportStructure src="../assets/assemblies/cables.snbt" />
  <IsometricCamera yaw="180" pitch="30" />
</GameScene>

МЭ-сети образуются и из соседних механизмов с поддержкой МЭ, но основной способ
растянуть МЭ-сеть на большие расстояния — кабели.

Кабели разных цветов не дают соседним кабелям соединяться друг с другом,
благодаря чему [каналы](../ae2-mechanics/channels.md) распределяются эффективнее. Они также влияют на цвет подключённых к ним терминалов,
так что все терминалы не обязаны быть фиолетовыми. Флюисовые кабели соединяются с кабелями любого другого цвета.

Важно: **КАНАЛЫ НИКАК НЕ СВЯЗАНЫ С ЦВЕТОМ КАБЕЛЯ**

## Важное замечание

**Если ты новичок в AE2 и не знаком с каналами, используй умные и плотные умные кабели везде, где можешь.
Они показывают, как каналы распределены по сети, и это делает их поведение понятнее.**

## Ещё одно замечание

**Это не трубы для предметов, жидкостей, энергии и прочего.** У них нет внутреннего инвентаря, поставщики шаблонов и механизмы не «проталкивают»
в них ничего: они лишь соединяют [устройства](../ae2-mechanics/devices.md) AE2 в сеть.

## Стеклянный кабель

<GameScene zoom="6" background="transparent">
<ImportStructure src="../assets/assemblies/fluix_glass_cable.snbt" />
<IsometricCamera yaw="195" pitch="30" />
</GameScene>

<ItemLink id="fluix_glass_cable" /> — самый простой в создании кабель, он передаёт энергию
и до 8 [каналов](../ae2-mechanics/channels.md). Он бывает 17 разных цветов, по умолчанию
флюисовый, и его можно перекрасить в любой цвет любым из 16 красителей.

Чтобы создать цветные кабели, окружи краситель любого типа 8 кабелями одного
типа (цвет кабелей не важен, но тип должен быть один и тот же:
стеклянные, умные и т. д.). Также кабели можно красить в мире любой кистью,
совместимой с Forge.

Любой цветной кабель можно скрафтить с ведром воды, чтобы смыть краситель.

Кабель можно покрыть шерстью, чтобы получить <ItemLink id="fluix_covered_cable" />, или скрафтить <ItemLink id="fluix_smart_cable" />, чтобы лучше понимать, что происходит с
твоими [каналами](../ae2-mechanics/channels.md).

<RecipeFor id="fluix_glass_cable" />

<RecipeFor id="blue_glass_cable" />

## Покрытый кабель

<GameScene zoom="6" background="transparent">
  <ImportStructure src="../assets/assemblies/fluix_covered_cable.snbt" />
  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

Покрытый вариант кабеля не даёт никаких игровых преимуществ перед <ItemLink id="fluix_glass_cable" />. Но его можно использовать
как альтернативный вариант оформления, если тебе больше нравится покрытый вид.

Красится так же, как <ItemLink id="fluix_glass_cable" />. Из четырёх <ItemLink id="fluix_covered_cable" /> можно скрафтить
<ItemLink id="fluix_covered_dense_cable" /> с редстоуном и светокамнем.

<Recipe id="network/cables/covered_fluix" />

<RecipeFor id="blue_covered_cable" />

## Плотный кабель

<GameScene zoom="6" background="transparent">
  <ImportStructure src="../assets/assemblies/fluix_covered_dense_cable.snbt" />
  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

Кабель повышенной ёмкости: может нести 32 канала, в отличие от обычного кабеля, который несёт только 8,
однако он не поддерживает шины, поэтому сначала нужно перейти с плотного кабеля на
кабель поменьше (например, <ItemLink id="fluix_glass_cable" /> или <ItemLink id="fluix_smart_cable" />), и только потом использовать шины или
панели.

Плотные кабели слегка переопределяют поведение каналов по «кратчайшему пути»: каналы идут кратчайшим путём к
плотному кабелю, а затем кратчайшим путём через этот плотный кабель к регулятору.

<Recipe id="network/cables/dense_covered_fluix" />

<RecipeFor id="blue_covered_dense_cable" />

## Умный кабель

<Row>
<GameScene zoom="6" background="transparent">
  <ImportStructure src="../assets/assemblies/fluix_smart_cable.snbt" />
  <IsometricCamera yaw="195" pitch="30" />
</GameScene>
<GameScene zoom="6" background="transparent">
  <ImportStructure src="../assets/assemblies/fluix_smart_dense_cable.snbt" />
  <IsometricCamera yaw="195" pitch="30" />
</GameScene>
</Row>

Внешне они немного похожи на <ItemLink id="fluix_covered_cable" />, но
выполняют диагностическую функцию: показывают использование каналов на кабелях.
Каналы отображаются светящимися цветными линиями, бегущими вдоль чёрной полосы на
кабеле, и так ты понимаешь, как каналы используются в
твоей сети. У обычных умных кабелей первые четыре канала показаны линиями цвета
кабеля, следующие четыре — белыми линиями. У плотного умного кабеля каждая полоса обозначает 4 канала.

В сетях с <ItemLink id="controller" /> линии на кабелях показывают точный путь каналов.

Умные кабели в сетях без регулятора вместо этого показывают количество используемых каналов во всей сети, а не количество каналов, проходящих через конкретный кабель.

Их тоже можно красить так же, как <ItemLink id="fluix_glass_cable" />.

<Recipe id="network/cables/smart_fluix" />

<Recipe id="network/cables/dense_smart_fluix" />

<RecipeFor id="blue_smart_cable" />
