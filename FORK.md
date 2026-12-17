# Форк WaySwitch (`rock3tup/WaySwitch`)

Публичный форк [`Wetoshkin/WaySwitch`](https://github.com/Wetoshkin/WaySwitch) для проверяемых обновлений.

## Что отличается от upstream

- Адреса обновлений, релизов и установщика ведут на этот форк.
- На Arch установщик форка не ставит upstream-пакет `wayswitch` из AUR, а собирает из исходников форка.
- Приватный режим по умолчанию: `[privacy] corrected_text = "detail_only"` (явный `legacy` в конфиге работает).

Идентификаторы приложения (`io.github.Wetoshkin.*`, D-Bus, Flatpak, расширение GNOME) не изменены.

## Синхронизация с upstream

Не используйте кнопку GitHub «Sync fork». Раз в сутки (и по кнопке `workflow_dispatch`) запускается
`.github/workflows/upstream-sync.yml`:

- безопасные изменения (только docs/tests/локализация/корневые `*.md`) с зелёными тестами помечаются `sync:safe` и сливаются автоматически;
- изменения кода, упаковки, workflow, зависимостей и данных помечаются `sync:review` и остаются открытым PR с отчётом;
- конфликты оформляются issue `sync-conflict` с `upstream-sha` в теле;
- закрытый без merge PR/issue для того же `upstream-sha` автоматически не переоткрывается.

## Релизы

Тег `vX.Y.Z` ставится вручную после проверки и пушится в форк; штатный `release.yml` собирает
`.deb`, `.rpm`, AppImage, Flatpak и `SHA256SUMS` и публикует релиз форка. Встроенный updater
форка предлагает только релизы форка.

## Установка

Ставить из проверенного тега/релиза форка с проверкой `SHA256SUMS`, а не через `curl | sh` из `main`.
