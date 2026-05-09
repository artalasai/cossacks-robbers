# 🎮 Казаки-Разбойники — Android GPS-игра

**Статус:** Проектирование завершено, начата реализация.

## Концепция

Мобильная многопользовательская GPS-игра по мотивам классических «Казаков-разбойников». Две команды на реальной местности: Казаки ловят Разбойников, Разбойники оставляют виртуальные стрелки-метки и прячут секретный пароль.

## Ключевые механики

- 🏃 **Два режима**: пеший (медленнее, радиус захвата 15м) и велосипедный (быстрее, радиус захвата 30м)
- 🔐 **Секретный пароль**: Разбойники загадывают слово, Казаки пытают пленных (угадывая буквы) или вводят полный пароль (3 попытки)
- 🗺️ **Стрелки-метки**: Разбойники оставляют виртуальные стрелки на карте (GPS + азимут)
- ⛓️ **Захват/Освобождение**: Пойманный разбойник отправляется в тюрьму (база казаков), может быть освобождён товарищами
- 👁️ **Режим зрителя**: Наблюдение за игрой по пригласительной ссылке

## Технический стек

| Компонент | Технология | Стоимость |
|-----------|-----------|-----------|
| Язык | Kotlin | Бесплатно |
| UI | Jetpack Compose + Material 3 | Бесплатно |
| Карты | **osmdroid** (OpenStreetMap) | **Бесплатно** |
| Геолокация | Fused Location Provider | Бесплатно |
| Бэкенд | Firebase Realtime DB (Spark) | **Бесплатно** |
| Аутентификация | Firebase Auth (anonymous) | Бесплатно |
| Cloud Functions | Firebase Functions (Spark = 2M/мес) | **Бесплатно** |
| Push | Firebase Cloud Messaging | Бесплатно |

## Архитектура

```
Clean Architecture + MVVM
├── data/       — Firebase, Location, DTO, RepoImpl
├── domain/    — Models, UseCases, Repository interfaces
└── presentation/ — Screens, ViewModels, Navigation, Theme
DI: Hilt
Навигация: Jetpack Navigation Compose
```

## Структура проекта (71+ файлов)

```
cossacks-robbers/
├── app/src/main/java/com/cossacks/game/
│   ├── data/auth/           — FirebaseAuthDataSource
│   ├── data/location/       — LocationDataSource, LocationForegroundService
│   ├── data/db/             — FirebaseDbDataSource, DTO, Mapper
│   ├── data/cloud/          — FirebaseFunctionDataSource
│   ├── data/repository/     — 7 реализаций репозиториев
│   ├── domain/model/        — 15 моделей
│   ├── domain/usecase/      — 18 UseCase'ов
│   ├── domain/repository/   — 7 интерфейсов
│   ├── presentation/navigation/ — NavRoutes, MainActivity, AppNavigation
│   ├── presentation/home/   — HomeScreen + VM
│   ├── presentation/lobby/  — Create/Join/Lobby + VM
│   ├── presentation/map/    — GameMapScreen + MapViewModel
│   ├── presentation/torture/ — TortureChoice + Answer
│   ├── presentation/password/ — PasswordSetup + Guess
│   ├── presentation/results/ — ResultsScreen + VM
│   ├── presentation/spectator/ — SpectatorScreen + VM
│   ├── presentation/common/ — Theme, Components
│   └── di/                  — 8 Hilt модулей
├── firebase/
│   ├── functions/src/       — 6 Cloud Functions (TypeScript)
│   └── rules/               — Security Rules (database.rules.json)
└── gradle/                  — build-файлы, version catalog
```

## Roadmap

| Этап | Сроки | Что делаем |
|------|-------|-----------|
| **MVP** | 2-3 нед | Лобби, карта, захват, стрелки |
| **Пароль+Пытки** | 1-2 нед | Пароль, пытка, освобождение |
| **UI/UX** | 1-2 нед | Результаты, зритель, уведомления |
| **Расширения** | 2-3 нед | Replay, капитаны, ложные метки |
| **Релиз** | 1-2 нед | Тестирование, батарея, APK |

## Бесплатность (обоснование)

1. **osmdroid** вместо Google Maps — OpenStreetMap тайлы бесплатны, без лимитов
2. **Firebase Spark** — 100MB RTDB хватит на десяток одновременных игр
3. **Cloud Functions** — 2M вызовов/месяц бесплатно (~100 за игру)
4. **Без Google Services** — не нужен Maps API ключ, не нужна привязка карты
5. **Единственный расход** — Firebase Blaze если игроков > 50/день (тогда ~$5/мес за трафик)

## Ключевые файлы разработки

- `PROJECT_SUMMARY.md` — этот файл
- Дизайн-спеки в корне проекта (`cossacks-architecture.md`, `game-mechanics-cossacks.md`, и т.д.)
- Код Android-приложения в `app/`
- Firebase Cloud Functions в `firebase/`

**Артал, @Artaltech, май 2026**
