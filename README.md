# План работы дома (ветка `worklist`)

Эта ветка только для тебя: в PR её не отправляй. Здесь подготовлены списки задач для пунктов 2 и 3,
а заметки (пункт 1) лежат в отдельных ветках `docs/*`, по одной на PR.

Всё посчитано на upstream main `3c375647` (28 ноября). Если main ушёл вперёд, перезапусти скрипты.

## Файлы

| Файл | Что внутри |
|---|---|
| `DEAD-LEMMAS.md` | Кандидаты в мёртвые леммы, по файлам, с чекбоксами. Часть A без атрибутов (начинать с неё), часть B с `@[simp]`/`@[fun_prop]` (осторожно). |
| `CRITICAL-PATH.md` | Оценка критического пути и самые тяжёлые места в его файлах. |
| `dead.py` | Скрипт, который строит список мёртвых лемм. |
| `critpath.py` | Скрипт критического пути: по строкам (оценка) или по логу сборки (точно). |

## Подготовка (Windows, PowerShell, один раз)

```powershell
cd путь\к\alpoge-rh-replay
git remote add upstream https://github.com/rohanarun/alpoge-rh-replay   # если ещё нет
git fetch upstream
git checkout main
git merge --ff-only upstream/main
git fetch origin worklist
git worktree add ..\worklist origin/worklist    # списки будут лежать рядом, в ..\worklist
cd grh
lake exe cache get
```

## Точный критический путь (сделать первым, ~10–20 минут сборки)

Оценка по строкам грубая. Точный путь даст полная пересборка проекта (без Mathlib, его кэш остаётся):

```powershell
cd grh
Remove-Item -Recurse -Force .lake\build
lake build 2>&1 | Tee-Object build.log
python ..\..\worklist\critpath.py build.log > critpath-exact.txt
```

После этого `lake exe cache get` вернёт кэш, если нужно. Если в логе нет строк вида
`Built New.Foo (12s)`, пришли мне кусок лога, поправлю скрипт.

## Пункт 2: удаление мёртвых лемм

Один PR = одна папка (например, все кандидаты из `src/Lib/DiscreteSeries/Bruhat/`).

```powershell
git checkout -b opt/dead-lemmas-bruhat upstream/main
# удалить леммы из списка (вместе с их docstring)
$env:LEAN_ABORT_ON_PANIC = "1"
lake env lean src\Lib\DiscreteSeries\Bruhat\FloorFibre.lean   # быстрая проверка самого файла
lake build                                                     # пересоберёт и всех, кто его импортирует
lake env lean scripts\PrintAxioms.lean                         # должно быть ровно propext, Classical.choice, Quot.sound
```

- Если сборка упала на `unknown identifier` в другом файле, значит лемма живая (ложное срабатывание):
  верни её и отметь в списке.
- Если после удаления лемма-помощник тоже стала неиспользуемой, перезапусти `python ..\..\worklist\dead.py .`,
  он найдёт следующий слой.
- Заголовок PR: `Opt: remove unused lemmas in Lib/DiscreteSeries/Bruhat`. В описании: список удалённых
  имён, время сборки до/после (здесь можно), вывод PrintAxioms.
- Не трогать `Challenge.lean`, `src/Statements.lean`, `comparator.json`, `src/Main.lean`.

## Пункт 3: сокращение доказательств на критическом пути

Только файлы из `critpath-exact.txt` меняют общее время сборки. Порядок:

1. Взять самый долгий файл из точного пути.
2. В начало файла (временно) `set_option profiler true` и `set_option profiler.threshold 200`,
   прогнать `lake env lean <файл> 2>&1 | Tee-Object prof.txt`. Видно, какие леммы и тактики тормозят.
3. Типовые ускорения: `simp` → `simp only [...]` (подсказка через `simp?`), `grind`/`aesop` → явный терм
   или `exact`, лишние `import` убрать, тяжёлую лемму разбить на две.
4. Мерить: `Measure-Command { lake env lean <файл> }` до и после, 2–3 раза.
5. Не поднимать `maxHeartbeats`, не добавлять `sorry`, `native_decide`, новые `axiom`.
6. Заголовок PR: `Opt: <File>`, в описании время до/после и PrintAxioms.

Перед стартом проверь открытые PR на тот же файл (apoursh работает быстро):
https://github.com/rohanarun/alpoge-rh-replay/pulls
