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

Сначала включён украинский. Другой язык выбирается в настройках игры, внизу окна: после кнопки «Применить» игра выйдет в главное меню и продолжит уже на нём. То же самое делает `Язык - Language.bat`, пока игра закрыта. `Удалить перевод - Uninstall.bat` убирает мод. Файлы игры не меняются, сохранения не затрагиваются.

Не работает? Создай Issue и приложи файл `BepInEx\LogOutput.log`.

### Встановлення українською
1. Завантажити архів із розділу Releases.
2. У Steam: правою кнопкою по грі → Керувати → Переглянути локальні файли.
3. Розпакувати все з архіву в цю папку, поруч із `copOS.exe`, і запустити гру через Steam. Українська ввімкнена одразу, іншу мову можна вибрати в налаштуваннях гри.

## Языки
| Язык | Папка | Состояние |
|---|---|---|
| Русский | `lang/ru` | переведено всё, идёт проверка в игре |
| Украинский | `lang/uk` | переведено всё, в игре ещё не проверен |

## Папки
- `build.py` – вся сборка: данные из игры, один язык, архив для игроков
- `common/` – код, общий для всех языков: `RuLoc.cs` (подставляет перевод в игре), `Patch.cs` (загружается через BepInEx и подключает `RuLoc` к игре при запуске), остальное собирает таблицы и рисует картинки
- `lang/<язык>/src/` – всё, что меняет переводчик: тексты, `sites/` (надписи на сайтах), `book.py` (учебник), `evidence.py` (улики и ордера), `docs.py`, `bios.py`
- `lang/<язык>/data/` – результат сборки, попадает в мод
- `fonts/` – шрифты с кириллицей для картинок и `game/` – шрифты для самой игры. Главный из них, `W95FA-Cyrillic.ttf`, – шрифт игры, в который дорисованы русские и украинские буквы (`W95FA-Cyrillic.txt`, сборка `tools/font.py`)
- `release/` – файлы для игрока, которые кладутся в архив
- `tests/` – проверка патчера на DLL игры
- `licenses/` – лицензии загрузчика и шрифтов
- `tools/` – `extract.py` и `strs.cs` достают из игры всё нужное, `cmp.py` показывает картинки «было – стало»

## Чего здесь нет
DLL игры и исходных картинок. Их достаёт из твоей копии `python build.py game`.

## Сборка
Работает на Windows и Linux. Нужны [Python 3.12+](https://www.python.org/downloads/) и [.NET SDK 8+](https://dotnet.microsoft.com/download).

Windows (PowerShell), путь к игре указать свой:

```
python -m pip install -r requirements.txt
python -m playwright install chromium
$env:DD_GAME = "C:\Program Files (x86)\Steam\steamapps\common\Database Detective\copOS_Data"
python build.py game
python build.py ru
python build.py uk
python build.py release
```

`game` достаёт всё нужное из игры, `ru` и `uk` собирают языки (можно по шагам: `python build.py uk text pictures dll`), `release` делает архив для игроков.

В cmd вместо строки с `$env:` – `set DD_GAME=C:\...\copOS_Data`, в Linux – `export DD_GAME="/путь/copOS_Data"`, а команда может называться `python3`. Результат лежит в папке `work`, другую можно указать в `DD_WORK`. На Windows в путях к проекту и к `work` должны быть только латинские буквы.

Если игра обновилась и часть перевода перестала находиться, сборка завершится ошибкой и напишет, что именно пропало.

## Новый язык
Скопировать `lang/ru` в `lang/<язык>`, перевести `src/`, запустить `python build.py <язык>`, добавить язык в список `Languages` в `common/RuLoc.cs` и в `release/Язык - Language.bat`. В текстовых файлах слева от `|` английский оригинал, его менять нельзя. Если одно слово в разных местах переводится по-разному, помогает запись `Submit@Submit Button|Отправить`: после `@` стоит имя объекта игры, в котором лежит надпись.

## Права
Перевод сделан фанатами и не связан с разработчиком игры. Нужна купленная копия. Игра, её тексты и графика принадлежат их авторам.
Если правообладатель против, напишите в Issues: материалы будут удалены.

Unofficial fan translation, not affiliated with the developer; a purchased copy of the game is required. If you hold the rights and object, open an issue and the material will be removed.

Загрузчик [BepInEx](https://github.com/BepInEx/BepInEx) – MIT, [UnityDoorstop](https://github.com/NeighTools/UnityDoorstop) – LGPL 2.1, шрифты – SIL OFL 1.1.
