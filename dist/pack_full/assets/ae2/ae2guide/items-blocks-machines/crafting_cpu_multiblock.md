---
navigation:
  parent: items-blocks-machines/items-blocks-machines-index.md
  title: Мультиблок процессора изготовления (хранилище, сопроцессор, монитор, блок)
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

# Процессор изготовления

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

Процессоры изготовления управляют запросами/заданиями на создание. Они хранят промежуточные ингредиенты, пока выполняются многоэтапные задания
на создание, влияют на то, насколько большими могут быть задания, и в некоторой степени на скорость их выполнения. Подробности см. в разделе [автосоздание](../ae2-mechanics/autocrafting.md).

Каждый процессор изготовления обрабатывает 1 запрос или задание, так что если хочешь запросить сразу и вычислительный процессор, и 256 блоков гладкого камня, понадобятся 2 мультиблока CPU.

Их можно настроить на обработку запросов от игроков, от автоматики (шины экспорта и интерфейсы) или от обоих.

Нажав ПКМ по такому блоку, можно открыть экран состояния создания, где видно прогресс задания, которое обрабатывает CPU.

## Настройки

*   CPU можно настроить на приём запросов только от игроков, только от автоматики (например, от <ItemLink id="export_bus" /> с
    <ItemLink id="crafting_card" />) или от обоих.

## Постройка

Процессоры изготовления — это мультиблоки, они должны быть сплошными прямоугольными параллелепипедами без пустот. Они состоят из нескольких компонентов.

В каждом CPU должен быть как минимум 1 блок хранилища изготовления (и минимально рабочий CPU на самом деле — это одно хранилище изготовления на 1k).

# Блок создания

<BlockImage id="crafting_unit" scale="4" />

(Необязательно) Блоки создания просто заполняют пространство в CPU, чтобы он стал сплошным прямоугольным параллелепипедом, если не хватает
других компонентов. Они также служат базовым ингредиентом для остальных компонентов.

<RecipeFor id="crafting_unit" />

# Хранилище изготовления

<Row>
  <BlockImage id="1k_crafting_storage" scale="4" />

  <BlockImage id="4k_crafting_storage" scale="4" />

  <BlockImage id="16k_crafting_storage" scale="4" />

  <BlockImage id="64k_crafting_storage" scale="4" />

  <BlockImage id="256k_crafting_storage" scale="4" />
</Row>

(Обязательно) Хранилища изготовления бывают всех стандартных размеров ячеек (1k, 4k, 16k, 64k, 256k). Они хранят ингредиенты и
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

# Блок совместной обработки изготовления

<BlockImage id="crafting_accelerator" scale="4" />

(Необязательно) Блоки совместной обработки изготовления заставляют систему чаще отправлять партии ингредиентов из <ItemLink id="pattern_provider" />.
Это позволяет им успевать за быстро работающими механизмами. Например, поставщик шаблонов в окружении
<ItemLink id="molecular_assembler" /> может подавать ингредиенты быстрее, чем способен переработать один сборщик, и тогда
партии ингредиентов распределяются между окружающими сборщиками.

<RecipeFor id="crafting_accelerator" />

# Монитор изготовления

<BlockImage id="crafting_monitor" scale="4" />

(Необязательно) Монитор изготовления показывает задание, которое CPU обрабатывает в данный момент.
Экран можно покрасить с помощью <ItemLink id="color_applicator" />.

<RecipeFor id="crafting_monitor" />
