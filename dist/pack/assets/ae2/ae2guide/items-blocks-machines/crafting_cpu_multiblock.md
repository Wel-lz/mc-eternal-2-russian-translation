---
navigation:
  parent: items-blocks-machines/items-blocks-machines-index.md
  title: Crafting CPU Multiblock (Storage, Coprocessor, Monitor, Unit)
  icon: 1k_crafting_storage
  position: 210
categories:
- devices
item_ids:
- ae2:1k_crafting_storage
- ae2:4k_crafting_storage
- ae2:16k_crafting_storage
- ae2:64k_crafting_storage
- ae2:256k_crafting_storage
- ae2:crafting_accelerator
- ae2:crafting_monitor
- ae2:crafting_unit
---

# The Crafting CPU

<GameScene zoom="4" background="transparent">
  <ImportStructure src="../assets/assemblies/crafting_cpus.snbt" />
  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

<Row>
  <BlockImage id="1k_crafting_storage" scale="4" />

  <BlockImage id="crafting_accelerator" scale="4" />

  <BlockImage id="crafting_monitor" scale="4" />

  <BlockImage id="crafting_unit" scale="4" />
</Row>

Crafting CPU управляют запросами/заданиями на создание. Они хранят промежуточные ингредиенты, пока выполняются многоэтапные задания
на создание, влияют на то, насколько большими могут быть задания, и в некоторой степени на скорость их выполнения. Подробности см. в разделе [автосоздание](../ae2-mechanics/autocrafting.md).

Каждый Crafting CPU обрабатывает 1 запрос или задание, так что если хочешь запросить сразу и Calculation Processor, и 256 Smooth Stone, понадобятся 2 мультиблока CPU.

Их можно настроить на обработку запросов от игроков, от автоматики (Export Bus и Interface) или от обоих.

Нажав ПКМ по такому блоку, можно открыть экран состояния создания, где видно прогресс задания, которое обрабатывает CPU.

## Настройки

*   CPU можно настроить на приём запросов только от игроков, только от автоматики (например, от <ItemLink id="export_bus" /> с
    <ItemLink id="crafting_card" />) или от обоих.

## Постройка

Crafting CPU — это мультиблоки, они должны быть сплошными прямоугольными параллелепипедами без пустот. Они состоят из нескольких компонентов.

В каждом CPU должен быть как минимум 1 блок Crafting Storage (и минимально рабочий CPU на самом деле — это один 1k Crafting Storage).

# Crafting Unit

<BlockImage id="crafting_unit" scale="4" />

(Необязательно) Crafting Unit просто заполняют пространство в CPU, чтобы он стал сплошным прямоугольным параллелепипедом, если не хватает
других компонентов. Они также служат базовым ингредиентом для остальных компонентов.

<RecipeFor id="crafting_unit" />

# Crafting Storage

<Row>
  <BlockImage id="1k_crafting_storage" scale="4" />

  <BlockImage id="4k_crafting_storage" scale="4" />

  <BlockImage id="16k_crafting_storage" scale="4" />

  <BlockImage id="64k_crafting_storage" scale="4" />

  <BlockImage id="256k_crafting_storage" scale="4" />
</Row>

(Обязательно) Crafting Storage бывают всех стандартных размеров ячеек (1k, 4k, 16k, 64k, 256k). Они хранят ингредиенты и
промежуточные ингредиенты, участвующие в создании, так что чтобы CPU справлялся с заданиями
с большим числом ингредиентов, нужно больше хранилищ или хранилища побольше.

<Column>
  <Row>
    <RecipeFor id="1k_crafting_storage" />

    <RecipeFor id="4k_crafting_storage" />

    <RecipeFor id="16k_crafting_storage" />
  </Row>

  <Row>
    <RecipeFor id="64k_crafting_storage" />

    <RecipeFor id="256k_crafting_storage" />
  </Row>
</Column>

# Crafting Co-Processing Unit

<BlockImage id="crafting_accelerator" scale="4" />

(Необязательно) Сопроцессоры создания заставляют систему чаще отправлять партии ингредиентов из <ItemLink id="pattern_provider" />.
Это позволяет им успевать за быстро работающими механизмами. Например, Pattern Provider в окружении
<ItemLink id="molecular_assembler" /> может подавать ингредиенты быстрее, чем способен переработать один Assembler, и тогда
партии ингредиентов распределяются между окружающими Assembler.

<RecipeFor id="crafting_accelerator" />

# Crafting Monitor

<BlockImage id="crafting_monitor" scale="4" />

(Необязательно) Crafting Monitor показывает задание, которое CPU обрабатывает в данный момент.
Экран можно покрасить с помощью <ItemLink id="color_applicator" />.

<RecipeFor id="crafting_monitor" />
