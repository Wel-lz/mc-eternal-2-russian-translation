---
navigation:
  parent: items-blocks-machines/items-blocks-machines-index.md
  title: Плоскость уничтожения
  icon: annihilation_plane
  position: 210
categories:
- devices
item_ids:
- ae2:annihilation_plane
---

# Плоскость уничтожения

<GameScene zoom="8" background="transparent">
<ImportStructure src="../assets/blocks/annihilation_plane.snbt" />
</GameScene>

Плоскость уничтожения ломает блоки и подбирает предметы. Она работает похоже на <ItemLink id="import_bus" />, отправляя всё
в [хранилище сети](../ae2-mechanics/import-export-storage.md). Чтобы предмет был подобран, он должен столкнуться с
гранью плоскости: в области она ничего не подбирает.

Плоскости уничтожения можно зачаровать любыми зачарованиями для кирки, так что да, можно поставить на несколько штук безумные уровни удачи и
[автоматизировать переработку руды](../example-setups/ore-fortuner.md), если сборка это позволяет. Кроме того, шёлковое касание делает
то, что от него ожидаешь, эффективность снижает затраты энергии на разрушение блока, а прочность даёт шанс вообще не потратить энергию.

Это [подчасти кабеля](../ae2-mechanics/cable-subparts.md).

**НЕ ЗАБУДЬ РАЗРЕШИТЬ ФЕЙКОВЫХ ИГРОКОВ В ПРИВАТЕ ЧАНКА**

## Фильтрация

Плоскость уничтожения ломает блок или подбирает предмет, только если может сохранить получившиеся дропы/предметы
в своей сети. Значит, чтобы её отфильтровать, *нужно ограничить то, что может храниться в её сети*, скорее всего, поместив
её в [подсеть](../ae2-mechanics/subnetworks.md). Для этого можно [разметить](cell_workbench.md) <ItemLink id="storage_bus" />
или [ячейку](../items-blocks-machines/storage_cells.md).

<GameScene zoom="6" interactive={true}>
  <ImportStructure src="../assets/assemblies/annihilation_filtering.snbt" />

  <DiamondAnnotation pos="1 0.5 0.5" color="#00ff00">
        Фильтр на то, что выпадает из ломаемого объекта.
  </DiamondAnnotation>

  <DiamondAnnotation pos=".5 0.5 2.5" color="#00ff00">
        Разметка на то, что выпадает из ломаемого объекта.
  </DiamondAnnotation>

  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

Повторю: фильтрация идёт *по выпадающим предметам*. Например, если нужно фильтровать разрушение <ItemLink id="minecraft:amethyst_cluster" />,
понадобится плоскость с шёлковым касанием, иначе все предыдущие стадии роста не дают ничего, и плоскость сломает их в любом случае,
ведь сеть всегда может сохранить «ничего».

## Рецепт

<RecipeFor id="annihilation_plane" />
