<a name="top"></a>
<div align="center">

[🇬🇧 English](README.en.md)　[🇮🇷 فارسی](README.fa.md)　[🇸🇦 العربية](README.ar.md)　**🇷🇺 Русский**　[🇨🇳 中文](README.zh.md)

<img src="docs/prism/hero.svg" width="100%" alt="Penka · Codex · UI / API / QA">

<a href="docs/SKILLS.md"><img width="48%" src="docs/prism/ru0.svg" alt="286 навыков"></a> <a href="plugins/penka/skills/penka-ui-lab/SKILL.md"><img width="48%" src="docs/prism/ru1.svg" alt="8 стилей интерфейса"></a>

<a href="plugins/penka/skills/penka-blueprint/assets/starter/README.md"><img width="48%" src="docs/prism/ru2.svg" alt="6 демоприложений"></a> <a href="plugins/penka/skills/penka-typography-engineering/SKILL.md"><img width="48%" src="docs/prism/ru3.svg" alt="40 файлов персидских шрифтов"></a>

<h1 dir="ltr">Penka для Codex · 286 навыков для ИИ-ассистентов</h1>
<p dir="ltr">Penka помогает ИИ-ассистенту проектировать интерфейсы, проверять API, воспроизводить ошибки и тестировать исправления. Начните с задачи в своём репозитории или запустите локальные примеры совместной работы, автоматизации и работы с базами данных.</p>

<a href="https://github.com/SoPenka/Penka/raw/refs/heads/main/Penka-10.8.0-Public.zip"><img width="48%" src="docs/prism/ru4.svg" alt="⬇️ Скачать версию 10.8.0"></a> <a href="docs/SKILLS.md"><img width="48%" src="docs/prism/ru5.svg" alt="286 · Penka"></a>

[**⬇️ Скачать версию 10.8.0**](https://github.com/SoPenka/Penka/raw/refs/heads/main/Penka-10.8.0-Public.zip)　·　**Пока бесплатно**

[Установка](#start)  ·  [Навыки](#skills)  ·  [Лаборатория](#live)  ·  [Галерея](#vitrin)  ·  [Запросы](#examples)  ·  [Вопросы](#faq)  ·  [История версий](#releases)

</div>

<div dir="ltr">

<a name="start"></a>

<img src="docs/prism/s0.svg" width="100%" alt="">

## 🚀 Установка Penka из GitHub

Понадобятся Git и версия Codex CLI с поддержкой плагинов. Этими командами мы установили и включили версию 10.8.0 в чистом профиле Codex CLI 0.172.0-alpha.2.

<div dir="ltr">

```sh
codex plugin marketplace add SoPenka/Penka --ref main --json
codex plugin add parsa-dev-studio@penka-public --json
codex plugin list --json
```

</div>

В разделе `installed` найдите `parsa-dev-studio@penka-public` с версией `10.8.0` и флагом `enabled: true`. В интерфейсе плагин называется Penka.

<details>
<summary><b>📦 Обновление, проверка и загрузка ZIP</b></summary>

**Обновление каталога и повторная установка из него**

<div dir="ltr">

```sh
codex plugin marketplace upgrade penka-public --json
codex plugin add parsa-dev-studio@penka-public --json
codex plugin list --json
```

</div>

### ZIP для ручной установки в других совместимых средах

[**⬇️ Скачать версию 10.8.0**](https://github.com/SoPenka/Penka/raw/refs/heads/main/Penka-10.8.0-Public.zip)

1. Скачайте и распакуйте архив.
2. Используйте совместимую среду с поддержкой навыков и следуйте её инструкциям.
3. Опишите проект, ограничения и желаемый результат, выбрав подходящие навыки при наличии такой возможности.
4. Проверьте изменения и выполните тесты проекта.

<div dir="ltr">

SHA-256 · Penka-10.8.0-Public.zip

~~~text
6f784b4e6d0174e0b6df0ffc289f57a53140104a58f9335f0b644e148fb23e19
~~~

</div>

</details>

После установки выберите Penka в своей среде и задайте конкретную задачу.

> Обновляй остатки товаров на панели в реальном времени. Сохраняй неотправленные правки при потере связи. Проверь одновременное изменение одного товара с двух аккаунтов и покажи разрешение конфликта.

<a name="skills"></a>

<img src="docs/prism/s1.svg" width="100%" alt="">

## 🧩 Как выбрать навык для проекта

Ссылки ведут к руководствам и запускаемым примерам. Планировщик режимов подберёт небольшой набор инструкций под задачу.

### <img src="docs/prism/i7.svg" width="35" alt=""> Диагностика проекта

Изучите структуру и инструменты, воспроизведите ошибку в отдельной копии и проверьте исправление.

[Doctor](plugins/penka/skills/penka-doctor/SKILL.md) · [AutoFix](plugins/penka/skills/penka-autofix/SKILL.md) · [Modes](plugins/penka/skills/penka-modes/SKILL.md)

### <img src="docs/prism/i8.svg" width="35" alt=""> Дизайн и доступность

Сравните восемь стилей, экспортируйте переменные CSS и проверьте мобильную вёрстку в двух темах и обоих направлениях письма.

[UI Lab](plugins/penka/skills/penka-ui-lab/SKILL.md) · [Liquid Glass](plugins/penka/skills/penka-design-collection/SKILL.md) · [RTL](plugins/penka/skills/penka-persian-rtl-advanced/SKILL.md)

### <img src="docs/prism/i9.svg" width="35" alt=""> Веб и мобильная разработка

Подключите React или Next.js к API, проверьте права WordPress или продумайте работу приложения без сети.

[React](plugins/penka/skills/react-expert/SKILL.md) · [WordPress](plugins/penka/skills/wordpress-pro/SKILL.md) · [Mobile](plugins/penka/skills/penka-mobile-desktop/SKILL.md)

### <img src="docs/prism/i10.svg" width="35" alt=""> Базы данных

Спроектируйте связи таблиц, проверьте SQLite и индексы PostgreSQL, отработайте восстановление из копии.

[SQLite](plugins/penka/skills/penka-database/SKILL.md) · [PostgreSQL](plugins/penka/skills/postgres-pro/SKILL.md) · [Redis](plugins/penka/skills/penka-redis-core/SKILL.md)

### <img src="docs/prism/i11.svg" width="35" alt=""> Безопасность

Перед выпуском проверьте роли, сроки действия сессий, хранение ключей и зависимости.

[Access](plugins/penka/skills/penka-access-control-security/SKILL.md) · [Sessions](plugins/penka/skills/penka-session-guardian/SKILL.md) · [Review](plugins/penka/skills/penka-secure-code-review/SKILL.md)

### <img src="docs/prism/i12.svg" width="35" alt=""> Данные и автоматизация

Сверьте CSV, найдите повторяющиеся ключи в таблице и проверьте процессы n8n на тестовых данных.

[Data Studio](plugins/penka/skills/penka-data-studio/SKILL.md) · [n8n](plugins/penka/skills/using-n8n-skills-official/SKILL.md) · [Automation](plugins/penka/skills/penka-automation-lab/SKILL.md)

### <img src="docs/prism/i13.svg" width="35" alt=""> Тесты и выпуск

Сравните снимки экрана, запустите регрессионные тесты и проверьте план отката.

[Visual QA](plugins/penka/skills/penka-visual-qa/SKILL.md) · [Inspector](plugins/penka/skills/penka-inspector/SKILL.md) · [Benchmark](plugins/penka/skills/penka-benchmark/SKILL.md)

**[🗂️ Каталог всех 286 навыков](docs/SKILLS.md)**

### 🎨 [Локальный дизайн](plugins/penka/skills/penka-local-design/scripts/README.md)

16 локальных сценариев для дизайн-систем, прототипов, компонентов, снимков HTML и видео без звука. Python 3.10+ без сторонних пакетов и внешних аккаунтов. Для сборки компонентов нужна соответствующая среда.

<a name="live"></a>

## ⚡ Совместная работа через WebSocket и SSE

<img src="docs/prism/pulse.svg" width="100%" alt="WebSocket · 1,000 · p95 256.83 ms">

Откройте таблицу в двух профилях браузера. Измените одну ячейку онлайн и офлайн, сравните версии и выберите нужную. Измените права коллеги во время работы. Есть очередь операций, история и отдельный пример слияния текста с Yjs.

[Запуск](plugins/penka/skills/penka-realtime-engineering/lab/README.md) · [Выбор транспорта](plugins/penka/skills/penka-realtime-engineering/INTEGRATION.md) · [Результаты](plugins/penka/skills/penka-realtime-engineering/VALIDATION.md)

> **Локальный тест**<br>
> Два процесса на одном компьютере доставили одно обновление по 1000 соединениям WebSocket. Для 95% соединений задержка не превысила 256,83 мс. Производительность рабочего сервера нужно измерять отдельно.

<a name="vitrin"></a>

<img src="docs/prism/s3.svg" width="100%" alt="">

## 🛍️ Vitrin · Магазин на пяти языках

Сравните темы и откройте карточку товара. Язык снимков меняется вместе с языком страницы. Заказы и оплата имитируются.

<a href="vitrin-ru-light.jpg"><img src="vitrin-ru-light.jpg" alt="Vitrin · Светлая тема" width="100%"></a>

<table><tr><td width="50%" align="center"><a href="vitrin-ru-dark.jpg"><img src="vitrin-ru-dark.jpg" alt="Vitrin · Тёмная тема" width="100%"></a><br><sub>Тёмная тема</sub></td><td width="50%" align="center"><a href="vitrin-ru-product.jpg"><img src="vitrin-ru-product.jpg" alt="Vitrin · Описание и характеристики товара" width="100%"></a><br><sub>Описание и характеристики товара</sub></td></tr></table>

<a name="examples"></a>

<img src="docs/prism/s4.svg" width="100%" alt="">

## 💬 Примеры запросов

Приложите нужные файлы, укажите ограничения проекта и критерии приёмки.

<details>
<summary><b>🎨 Мобильная версия</b></summary>

> Проверь страницу товара при ширине 360 пикселей. Сохрани фирменные цвета, сделай цену и кнопку покупки заметнее. Устрани горизонтальную прокрутку при длинном названии. Покажи результат в обеих темах.

</details>

<details>
<summary><b>🛒 Ошибка корзины</b></summary>

> При быстром двойном нажатии товар добавляется дважды. Воспроизведи ошибку, проследи путь запроса до API и добавь тесты на повторные нажатия и обрыв соединения.

</details>

<details>
<summary><b>🔎 Проверка перед релизом</b></summary>

> Пройди регистрацию на русском и английском языках только с клавиатуры. Для каждой ошибки укажи серьёзность, шаги воспроизведения и способ исправления. Отдельно перечисли проверки, которые не удалось выполнить.

</details>

<a name="faq"></a>

## <img src="docs/prism/i5.svg" width="32" alt=""> Вопросы

<details>
<summary><b>Входит ли в Penka модель ИИ?</b></summary>

Модель, инструменты и разрешения предоставляет среда запуска. Penka содержит инструкции, скрипты и примеры. Перед запуском изучите код.

</details>

<details>
<summary><b>Можно ли работать без Codex?</b></summary>

Некоторые среды поддерживают загрузку пакета или отдельных инструкций. Следуйте документации среды. В публичном каталоге плагинов ChatGPT Penka пока нет.

</details>

<details>
<summary><b>Можно ли использовать бесплатно?</b></summary>

Сейчас использование бесплатное. Изменение и распространение оригинальных материалов Penka запрещено. У сторонних компонентов свои лицензии.

</details>

<a name="releases"></a>

## <img src="docs/prism/i6.svg" width="32" alt=""> История версий

<details>
<summary><b>10.8.0 · 10.7.0 · 10.6.1 · 10.6.0 · 10.5.0 · 10.4.0</b></summary>

### Penka 10.8.0

16 локальных сценариев для дизайн-систем, прототипов, компонентов, снимков HTML и видео без звука. Python 3.10+ без сторонних пакетов и внешних аккаунтов. Для сборки компонентов нужна соответствующая среда.

### Penka 10.7.0

Проверка выравнивания, интервалов и обрезки на разных экранах. Прямой выбор навыков по имени и приоритет адаптивной вёрстки. В браузере проверено 36 локальных сценариев для обоих направлений письма.

### Penka 10.6.1

Проверки браузера совместимы с политикой защиты содержимого страницы.

[Live Lab](plugins/penka/skills/penka-realtime-engineering/lab/README.md)

### Penka 10.6.0

Совместное редактирование с очередью офлайн, разрешением конфликтов, присутствием, правами и историей. Одно обновление проверено на 1000 локальных подключениях.

[Live Lab](plugins/penka/skills/penka-realtime-engineering/lab/README.md)

### Penka 10.5.0

Обновления в реальном времени во всех шести шаблонах. Поток событий WebSocket и SSE для приложений и сервисов с восстановлением событий по порядку и локальными тестами.

[Realtime](plugins/penka/skills/penka-realtime-engineering/INTEGRATION.md) · [Validation](plugins/penka/skills/penka-realtime-engineering/VALIDATION.md)

### Penka 10.4.0

Выбор инструкций без повторов, ограничение объёма текста, локальные заметки с подтверждением и проверки выпуска. Экспорт переменных CSS для восьми стилей.

[Validation](plugins/penka/skills/penka-benchmark/VALIDATION-10.4.md)

</details>

<details>
<summary><b>10.3.0 → 9.0.0</b></summary>

### Penka 10.3.0

Проверены диапазоны в Google Таблицах, официальные сигнатуры ClamAV и локальное восстановление шести шаблонов с HTTPS. AWS KMS и Power BI проверены в симуляции.

[Validation](plugins/penka/skills/penka-benchmark/VALIDATION-10.3.md)

### Penka 10.2.0

Проверены MySQL, MongoDB, Redis, Google Таблицы и ClamAV. Новые адаптеры AWS KMS и Power BI проверены в симуляции. Ниже приведены результаты локальной модели и ограничения.

[Validation](plugins/penka/skills/penka-benchmark/VALIDATION.md)

### Penka 10.1.0

270 навыков · Случайные публичные идентификаторы, управление сеансами, обновление хешей, TOTP администратора, подтверждение ключом доступа, уведомления чата, метаданные PostgreSQL и локальные тесты криптографии. Перед обновлением сделайте резервную копию. Старые сеансы завершатся. Перед внедрением проверьте примеры.

[Security](plugins/penka/skills/penka-security/SKILL.md) · [PQC](plugins/penka/skills/penka-post-quantum/SKILL.md) · [Migration](plugins/penka/skills/penka-blueprint/assets/starter/README.md)

### Penka 10.0.0

255 навыков · Проверка SQLite, схема таблиц, копирование и очистка персидского текста в копии. Семь руководств от пяти поставщиков, отчёт по проекту, шесть стилей и шесть локальных командных демо. Используйте тестовые данные. Внешние сервисы и сравнение моделей требуют настройки.

[Database Lab](plugins/penka/skills/penka-database/SKILL.md) · [Team demos](plugins/penka/skills/penka-blueprint/assets/starter/README.md)

### Penka 9.13.0

Проверяйте исправления в отдельных копиях Git и сравнивайте парные запуски перед выпуском. В комплекте шесть локальных однопользовательских шаблонов, три стиля интерфейса, сравнение снимков и таблиц, примеры n8n и кода. Для сравнения моделей задайте команды запуска.

Коллекция стилей · Попросите применить Clear Hybrid к панели вкладок или запросите совет. Стиль применяется только по вашему выбору.

[Liquid Glass · HTML](plugins/penka/skills/penka-design-collection/assets/clear-hybrid/Liquid-Glass-Day-Night.html) · [📖](plugins/penka/skills/penka-design-collection/assets/clear-hybrid/Liquid-Glass-Day-Night.md)

### Изменения версии 9.0.0

Новая айдентика и логотип Penka, переименованные навыки, 203 навыка и 40 файлов персидских шрифтов в публичном пакете.

</details>

### 📌 Важные сведения

Навыки содержат инструкции и не гарантируют результат или доступ ко всем инструментам. Возможности зависят от среды. В Vitrin используются демонстрационные данные и оплата. Из публичного пакета исключены 17 файлов шрифтов с невыясненными правами распространения.

### 🤝 Права и поддержка

Оригинальные материалы Penka предоставляются для использования без разрешения на изменение и распространение. Сторонние компоненты сохраняют свои лицензии. Поддержка: [parsa.nanakar@gmail.com](mailto:parsa.nanakar@gmail.com).

</div>

---

<div align="center">

<a href="#top">↑ Наверх</a>　·　<a href="mailto:parsa.nanakar@gmail.com">Поддержка</a>　·　<a href="https://github.com/SoPenka/Penka">GitHub</a>

</div>
