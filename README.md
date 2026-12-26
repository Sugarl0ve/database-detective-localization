# Database Detective: Minor Crimes Division – русификатор и украинский перевод

Неофициальный мод-перевод [Database Detective: Minor Crimes Division из Steam](https://store.steampowered.com/app/3950130/) на русский и украинский. Переведено всё: меню, дела, улики, ордера, учебник SQL и сайты внутри игры.

**Українською:** неофіційний український переклад (українізатор) гри Database Detective: Minor Crimes Division. [Встановлення](#встановлення-українською).

**In English:** unofficial Russian and Ukrainian translation mod for Database Detective: Minor Crimes Division. Unpack the archive from Releases into the game folder, next to `copOS.exe`.

Команды SQL, названия таблиц и колонок, значения из базы и озвучка остаются английскими: так задумано.

Проект – вайбкод: перевод, код, картинки и кириллицу в шрифте игры сделала нейросеть [Claude](https://claude.com) от Anthropic, а человек ставил задачи и проверял русскую версию в игре. Нашли неточность – создайте Issue.

## Установка
1. Скачать архив из раздела Releases.
2. В Steam: правой кнопкой по игре → Управление → Просмотреть локальные файлы.
3. Распаковать всё из архива в эту папку, рядом с `copOS.exe`, и запустить игру через Steam.

Сначала включён украинский. Для русского запустить `Язык - Language.bat` и нажать 2, там же включается английский. `Удалить перевод - Uninstall.bat` убирает мод. Файлы игры не меняются, сохранения не затрагиваются.

Не работает? Создай Issue и приложи файл `BepInEx\LogOutput.log`.

### Встановлення українською
1. Завантажити архів із розділу Releases.
2. У Steam: правою кнопкою по грі → Керувати → Переглянути локальні файли.
3. Розпакувати все з архіву в цю папку, поруч із `copOS.exe`, і запустити гру через Steam. Українська ввімкнена одразу.

## Языки
| Язык | Папка | Состояние |
|---|---|---|
| Русский | `lang/ru` | переведено всё, идёт проверка в игре |
| Украинский | `lang/uk` | переведено всё, в игре ещё не проверен |

## Папки
- `build.sh` – сборка одного языка одной командой
- `common/` – код, общий для всех языков: `RuLoc.cs` (подставляет перевод в игре), `Patch.cs` (загружается через BepInEx и подключает `RuLoc` к игре при запуске), остальное собирает таблицы и рисует картинки
- `lang/<язык>/src/` – всё, что меняет переводчик: тексты, `sites/` (надписи на сайтах), `book.py` (учебник), `evidence.py` (улики и ордера), `docs.py`, `bios.py`
- `lang/<язык>/data/` – результат сборки, попадает в мод
- `fonts/` – шрифты с кириллицей для картинок и `game/` – шрифты для самой игры. Главный из них, `W95FA-Cyrillic.ttf`, – шрифт игры, в который дорисованы русские и украинские буквы (`W95FA-Cyrillic.txt`, сборка `tools/font.py`)
- `release/` – файлы для игрока, которые кладутся в архив
- `tests/` – проверка патчера на DLL игры
- `licenses/` – лицензии загрузчика и шрифтов
- `tools/` – `release.sh` собирает архив, `extract.py` достаёт из игры всё нужное, `cmp.py` показывает картинки «было – стало»

## Чего здесь нет
DLL игры и исходных картинок. Их достаёт из твоей копии `tools/extract.py`.

## Сборка
Нужны Linux, .NET SDK 8+, mono, Python 3.12+ с пакетами `UnityPy TypeTreeGeneratorAPI opencv-python-headless pillow playwright fonttools skia-pathops`, шрифты Liberation.

```
export DD_GAME="/путь/к/Database Detective/copOS_Data" DD_WORK=/рабочая/папка
python3 tools/extract.py        # файлы игры -> DD_WORK (перевод перед этим выключить)
# строки из кода: собрать tools/strs.cs с Mono.Cecil и запустить на Scripts.dll > DD_WORK/out/strs.tsv
./build.sh ru                   # всё; или шаги: ./build.sh ru text pictures dll
./build.sh uk
tools/release.sh                # архив для игроков
```

Если игра обновилась и часть перевода перестала находиться, сборка завершится ошибкой и напишет, что именно пропало.

## Новый язык
Скопировать `lang/ru` в `lang/<язык>`, перевести `src/`, запустить `./build.sh <язык>`, добавить язык в `release/Язык - Language.bat`. В текстовых файлах слева от `|` английский оригинал, его менять нельзя.

## Права
Перевод сделан фанатами и не связан с разработчиком игры. Нужна купленная копия. Игра, её тексты и графика принадлежат их авторам.
Если правообладатель против, напишите в Issues: материалы будут удалены.

Unofficial fan translation, not affiliated with the developer; a purchased copy of the game is required. If you hold the rights and object, open an issue and the material will be removed.

Загрузчик [BepInEx](https://github.com/BepInEx/BepInEx) – MIT, [UnityDoorstop](https://github.com/NeighTools/UnityDoorstop) – LGPL 2.1, шрифты – SIL OFL 1.1.
