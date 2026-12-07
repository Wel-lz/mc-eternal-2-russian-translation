---
layout: default
---

Неофициальный русификатор сборки [MC Eternal 2](https://www.curseforge.com/minecraft/modpacks/mc-eternal-2) (MCE2) для Minecraft 1.20.1 на Forge. Переводит на русский язык квесты, достижения, дерево навыков, книги модов, обучающие сцены Ponder и подсказки к предметам. Сделан для версии сборки **1.3.1**.

<p>
  <a class="btn" href="https://github.com/Wel-lz/mc-eternal-2-russian-translation/releases/latest/download/MC-Eternal-2-RU-full.zip">Скачать русификатор</a>
  <a class="btn" href="https://github.com/Wel-lz/mc-eternal-2-russian-translation">Проект на GitHub</a>
</p>

## Что переведено на русский

- **Квесты** FTB Quests: названия, описания и подсказки — 4 614 записей.
- **Достижения** Minecraft и модов — 2 950 записей.
- **Прокачка**: Pufferfish Skills, Vampirism, Tombstone, Relics, исследования MineColonies.
- **Книги и руководства**: Botania, Ars Nouveau, Hex Casting, Occultism, руководство AE2, книги Alex's Mobs, бестиарий Ice and Fire.
- **Ponder** — обучающие сцены Create и дополнений.
- **Подсказки к предметам**, описания в JEI, советы на экране загрузки, диалоги с Barry.

Названия предметов, блоков и мобов оставлены английскими намеренно. Квест говорит «Найди Wither Heart» — и в JEI предмет ищется как `Wither Heart`. Интерфейс игры тоже остаётся английским.

## Как установить русификатор MC Eternal 2

1. Скачайте архив [MC-Eternal-2-RU-full.zip](https://github.com/Wel-lz/mc-eternal-2-russian-translation/releases/latest/download/MC-Eternal-2-RU-full.zip) и закройте игру.
2. Откройте папку сборки. В приложении CurseForge: правой кнопкой по MC Eternal 2 → **Open Folder**.
3. Сохраните копии папок `config/ftbquests/quests` и `kubejs/data` на случай, если захотите вернуть английские тексты.
4. Распакуйте архив в папку сборки с заменой файлов.
5. В игре откройте **Options → Resource Packs**, перенесите `MCE2-RU-Localization.zip` в правую колонку и поднимите на самый верх.
6. Язык игры оставьте **English (US)**.

Не хотите заменять файлы сборки — поставьте только [ресурс-пак](https://github.com/Wel-lz/mc-eternal-2-russian-translation/releases/latest/download/MCE2-RU-Localization.zip): положите его в папку `resourcepacks` и включите в настройках. Без перевода останется небольшая часть квестов и достижений.

## Частые вопросы

### Есть ли русский язык в MC Eternal 2?

В самой сборке русского перевода квестов нет. Этот русификатор добавляет его отдельным ресурс-паком и набором файлов с текстами.

### Нужно ли переключать язык игры на русский?

Нет. Русификатор подменяет английские тексты, поэтому язык игры должен оставаться English (US).

### Почему названия предметов на английском?

Чтобы предмет из квеста находился в JEI по тому же названию, что и в тексте, и чтобы оставались понятными вики и видео по модам.

### Работает ли перевод на сервере?

Ресурс-пак ставится каждому игроку и работает на любом сервере. Файлы из папок `config` и `kubejs` читает сервер, их нужно положить на сервер.

### Где сообщить об ошибке перевода?

В разделе [Issues](https://github.com/Wel-lz/mc-eternal-2-russian-translation/issues) на GitHub.

## Состояние

Бета-версия: перевод вычитан и проверен автоматически, в игре ещё не просматривался. Подробности, известные ограничения и исходные файлы — [в репозитории на GitHub](https://github.com/Wel-lz/mc-eternal-2-russian-translation).

Перевод любительский и не связан с авторами MC Eternal 2 и модов.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "inLanguage": "ru",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Есть ли русский язык в MC Eternal 2?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "В самой сборке русского перевода квестов нет. Русификатор добавляет его отдельным ресурс-паком и набором файлов с текстами."
      }
    },
    {
      "@type": "Question",
      "name": "Нужно ли переключать язык игры на русский?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Нет. Русификатор подменяет английские тексты, поэтому язык игры должен оставаться English (US)."
      }
    },
    {
      "@type": "Question",
      "name": "Почему названия предметов на английском?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Чтобы предмет из квеста находился в JEI по тому же названию, что и в тексте, и чтобы оставались понятными вики и видео по модам."
      }
    },
    {
      "@type": "Question",
      "name": "Работает ли перевод на сервере?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Ресурс-пак ставится каждому игроку и работает на любом сервере. Файлы из папок config и kubejs читает сервер, их нужно положить на сервер."
      }
    }
  ]
}
</script>
