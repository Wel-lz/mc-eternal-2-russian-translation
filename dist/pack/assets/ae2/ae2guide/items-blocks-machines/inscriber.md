---
navigation:
  parent: items-blocks-machines/items-blocks-machines-index.md
  title: Inscriber
  icon: inscriber
  position: 310
categories:
- machines
item_ids:
- ae2:inscriber
---

# Inscriber

<BlockImage id="inscriber" scale="8" />

Inscriber используется для нанесения рисунка на схемы и [процессоры](processors.md) с помощью [прессов](presses.md), а также для измельчения разных предметов в пыль.
Он работает как от энергии AE2 (AE), так и от Fabric/Forge Energy (E/FE). Inscriber может быть «сторонним»: предметы, вставленные с разных сторон,
попадают в разные слоты его инвентаря. Для этого его можно поворачивать с помощью <ItemLink id="certus_quartz_wrench" />.
Также его можно настроить так, чтобы он выталкивал результаты работы в соседние инвентари.

Размер входного буфера можно менять. Например, если ты подаёшь предметы из одного инвентаря в большой ряд Inscriber,
лучше выбрать маленький буфер, чтобы материалы распределялись между ними оптимальнее (а не так, что первый
Inscriber набирает 64, а остальные пустуют).

4 пресса для схем используются для создания [процессоров](processors.md)

<Row>
  <ItemImage id="silicon_press" scale="4" />

  <ItemImage id="logic_processor_press" scale="4" />

  <ItemImage id="calculation_processor_press" scale="4" />

  <ItemImage id="engineering_processor_press" scale="4" />
</Row>

Name Press тоже можно использовать для именования блоков, подобно наковальне; это удобно для подписи объектов в <ItemLink id="pattern_access_terminal" />.

<ItemImage id="name_press" scale="4" />

## Настройки

* Inscriber можно переключить в «сторонний» режим (описан ниже) или разрешить подачу в любой слот с любой стороны, а внутренний фильтр
    сам решит, что куда попадёт. В нестороннем режиме предметы нельзя извлекать из верхнего и нижнего слотов.
* Inscriber можно настроить так, чтобы он выталкивал предметы в соседние инвентари.
* Размер входного буфера можно менять: большой вариант подходит для отдельного Inscriber, который ты заполняешь вручную,
а маленький делает практичнее крупные параллельные установки.

## Интерфейс и стороны

В стороннем режиме Inscriber определяет, что куда идёт, по той стороне, с которой ты вставляешь или извлекаешь предметы.

![Inscriber GUI](../assets/diagrams/inscriber_gui.png) ![Inscriber Sides](../assets/diagrams/inscriber_sides.png)

A. **Верхний вход** — доступен с верхней стороны Inscriber (в этот слот можно и класть предметы, и забирать их)

B. **Центральный вход** — вставка через левую, правую, переднюю и заднюю стороны Inscriber (предметы можно только класть, забрать нельзя)

C. **Нижний вход** — доступен с нижней стороны Inscriber (в этот слот можно и класть предметы, и забирать их)

D. **Выход** — извлечение через левую, правую, переднюю и заднюю стороны Inscriber (предметы можно только забирать, класть нельзя)

## Простая автоматизация

Например, благодаря сторонности и возможности поворота Inscriber можно полуавтоматизировать так:

<GameScene zoom="4" background="transparent">
  <ImportStructure src="../assets/assemblies/inscriber_hopper_automation.snbt" />
  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

Либо просто подавай предметы в Inscriber и забирай их трубами в нестороннем режиме.

## Улучшения

Inscriber поддерживает следующие [улучшения](upgrade_cards.md):

*   <ItemLink id="speed_card" />

## Рецепт

<RecipeFor id="inscriber" />
