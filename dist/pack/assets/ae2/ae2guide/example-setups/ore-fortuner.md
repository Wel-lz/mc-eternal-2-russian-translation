---
navigation:
  parent: example-setups/example-setups-index.md
  title: Автоматический Ore Fortuner
  icon: minecraft:raw_iron
---

# Автоматизация усиления руд через Fortune

<ItemLink id="annihilation_plane" /> можно зачаровать любым зачарованием для кирки, включая Fortune, так что очевидный сценарий — наложить
Fortune на несколько штук и поручить <ItemLink id="formation_plane" /> и <ItemLink id="annihilation_plane" /> быстро ставить и
ломать руды.

Учти: поскольку <ItemLink id="import_bus" /> «разгоняются», схема сначала работает медленно, а полной скорости достигает через несколько секунд.

<GameScene zoom="6" interactive={true}>
  <ImportStructure src="../assets/assemblies/ore_fortuner.snbt" />

  <BoxAnnotation color="#dddddd" min="2.7 0 2" max="3 1 3">
        (1) Import Bus: в нём несколько Acceleration Card.
        <ItemImage id="speed_card" scale="2" />
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="0 0 2" max="2 1 2.3">
        (2) Formation Plane: в настройках по умолчанию.
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="0 0 0.7" max="2 1 1">
        (3) Annihilation Plane: интерфейса для настройки нет, но зачарованы на Fortune.
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="2.7 0 0" max="3 1 1">
        (4) Storage Bus: в настройках по умолчанию.
  </BoxAnnotation>

<DiamondAnnotation pos="3.5 0.5 2.5" color="#00ff00">
        Вход
    </DiamondAnnotation>

<DiamondAnnotation pos="3.5 0.5 0.5" color="#00ff00">
        Выход
    </DiamondAnnotation>

<DiamondAnnotation pos="4 0.5 1.5" color="#00ff00">
        К основной сети
    </DiamondAnnotation>

  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

## Настройки

*   В <ItemLink id="import_bus" /> (1) стоит несколько <ItemLink id="speed_card" />. Чем больше Formation Plane
    в массиве, тем больше карт нужно, ведь они заставляют Import Bus вытаскивать больше предметов за раз.
*   <ItemLink id="formation_plane" /> (2) находятся в настройках по умолчанию.
*   У <ItemLink id="annihilation_plane" /> (3) нет интерфейса, настроить их нельзя, но они зачарованы на Fortune.
*   <ItemLink id="storage_bus" /> (4) находится в настройках по умолчанию.

## Как это работает

1.  <ItemLink id="import_bus" /> в зелёной подсети импортирует блоки из первой бочки в [сетевое хранилище](../ae2-mechanics/import-export-storage.md)
2.  Единственное хранилище в зелёной подсети — это <ItemLink id="formation_plane" />, который ставит блоки.
3.  <ItemLink id="annihilation_plane" /> в оранжевой подсети ломает блоки, применяя к ним Fortune.
4.  <ItemLink id="storage_bus" /> в оранжевой подсети складывает результаты разрушения во вторую бочку.
