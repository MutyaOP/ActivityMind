# ActivityMind

Автор: Муталипов Алихан, ВТК-24-1Б

## Мәселе

Компьютерде жұмыс істегенде көп адам уақытының қайда кетіп жатқанын нақты білмейді, сондықтан өнімділігін бағалап, жақсарта алмайды. ActivityMind — компьютердегі белсенділікті автоматты түрде бақылайтын (Desktop Agent), оны жасанды интеллект арқылы талдайтын және жеке ұсыныстар беретін гибридті жүйе (веб-платформа). Жүйе студенттерге, бағдарламашыларға, фрилансерлерге және офис қызметкерлеріне уақытын бақылауға көмектеседі.

## Акторлар

- Пайдаланушы
- Админ
- Desktop Agent (сыртқы жүйе)
- AI Analyzer (сыртқы жүйе)

## Талаптар

### Функционалдық

1. Жүйе пайдаланушының белсенді қолданбалары мен терезелерін автоматты түрде бақылауы керек.
2. Жүйе әр қолданбаны пайдалану ұзақтығын және бос тұрған (әрекетсіз) кезеңдерді есептеуі керек.
3. Жүйе қолданбаларды категорияларға (жұмыс, оқу, бағдарламалау, қарым-қатынас, ойын-сауық) бөлуі және пайдаланушыға категорияны өзгертуге мүмкіндік беруі керек.
4. Жүйе өнімді белсенділік пен ойын-сауық қатынасын, қолданбалар арасында ауысу жиілігін талдауы керек.
5. AI-модуль күн, апта және ай бойынша өнімділікті бағалап, есеп пен ұсыныстар қалыптастыруы керек.
6. Жүйе күндік, апталық және айлық статистика мен графиктерді көрсетуі керек.
7. Жүйе есепті PDF немесе Excel форматына экспорттауға мүмкіндік беруі керек.
8. Жүйе пайдаланушыға мақсат қоюға және жоспарланған уақытты нақты уақытпен салыстыруға мүмкіндік беруі керек.
9. Жүйе пайдаланушыға мониторингті тоқтатып, қайта жалғастыруға мүмкіндік беруі керек.
10. Әкімші пайдаланушыларды, қолданба категорияларын және жүйе параметрлерін басқара алуы керек; әкімші пайдаланушының деректерін (тапсырмалар, уақыт, әдеттер, бағдарламалар — терезе атауларынсыз) көре алады.
11. Пайдаланушы баптауларда қараңғы / ашық тақырыпты және интерфейс тілін (қазақ, орыс, ағылшын) таңдай алуы керек.

### Функционалдық емес

1. Өнімділік: негізгі беттер қалыпты байланыста 3 секундтан артық жүктелмеуі керек.
2. Қауіпсіздік: құпиясөздер мен дербес деректер қорғалуы керек.
3. Сенімділік: Desktop Agent интернет болмаса да деректерді сақтап (SQLite), кейін серверге синхрондауы керек.
4. Ыңғайлылық: интерфейс техникалық білімі жоқ пайдаланушыға түсінікті болуы керек.
5. Масштабталу: архитектура пайдаланушылар санының өсуін қолдауы керек.
6. Үйлесімділік: веб-платформа заманауи браузерлерде, Desktop Agent Windows-та жұмыс істеуі керек.
7. Құпиялылық: жүйе пернетақта басуларын, құпиясөздерді, жеке хабарламалар мен құжат мазмұнын жазбауы керек; пайдаланушы мониторинг пен деректерін өзі басқара алуы керек.

## Диаграммалар

### 1. Use Case

![Use Case](diagrams/01-usecase.png)

### 2. Class

![Class](diagrams/02-class.png)

Диаграммада Strategy үлгісі көрсетілген: RecommendationService ережелерді RecommendationRule интерфейсі арқылы қолданады. Код: [code/Recommendations](code/Recommendations).

### 3. Activity: Өнімділік есебін құру және AI-ұсыныстарын алу

![Activity](diagrams/03-activity.png)

### 4. Sequence: Өнімділік есебін құру және AI-ұсыныстарын алу

![Sequence](diagrams/04-sequence.png)

### 5. ER диаграммасы

![ER](diagrams/05-er.png)

Деректер қоры: [db/schema.sql](db/schema.sql), [db/queries.sql](db/queries.sql) (SQLite 3). Іске қосу: `sqlite3 activitymind.db < db/schema.sql` немесе `python db/run_db.py`.

### 6. Архитектура (C4)

![Context](diagrams/05-c4-context.png)

![Container](diagrams/05-c4-container.png)

### 7. Интерфейс (Figma)

Figma прототипі: https://www.figma.com/design/IZf6DrsXhpg79G7nzP3jX3 (Present режимінде экрандар арасындағы өтулер жұмыс істейді; өтулердің сипаттамасы — [prototype.txt](prototype.txt)). Файлда «Прототип» беті (11 экран) және «Design System» беті (түстер, типографика, батырмалар, формалар, карточкалар) бар.

Экрандар [diagrams/ui](diagrams/ui) папкасында:

| Файл | Экран |
|---|---|
| [01-login.png](diagrams/ui/01-login.png) | Кіру |
| [02-register.png](diagrams/ui/02-register.png) | Тіркелу |
| [03-dashboard.png](diagrams/ui/03-dashboard.png) | Бақылау тақтасы |
| [04-tasks.png](diagrams/ui/04-tasks.png) | Тапсырмалар |
| [05-timer.png](diagrams/ui/05-timer.png) | Таймер |
| [06-habits.png](diagrams/ui/06-habits.png) | Әдеттер |
| [07-analytics.png](diagrams/ui/07-analytics.png) | Аналитика |
| [08-recommendations.png](diagrams/ui/08-recommendations.png) | Ұсыныстар |
| [09-devices.png](diagrams/ui/09-devices.png) | Құрылғылар (Desktop Agent) |
| [10-profile.png](diagrams/ui/10-profile.png) | Профиль |
| [11-admin-dashboard.png](diagrams/ui/11-admin-dashboard.png) | Әкімші: статистика |
| [12-admin-users.png](diagrams/ui/12-admin-users.png) | Әкімші: пайдаланушылар |
| [13-mobile-dashboard.png](diagrams/ui/13-mobile-dashboard.png) | Мобильді көрініс |
| [14-settings.png](diagrams/ui/14-settings.png) | Баптаулар (тақырып, тіл) |
| [15-activity.png](diagrams/ui/15-activity.png) | Белсенділік |
| [00-design-system.png](diagrams/ui/00-design-system.png) | Дизайн-жүйе |

![Кіру](diagrams/ui/01-login.png)

![Бақылау тақтасы](diagrams/ui/03-dashboard.png)

### 8. Сапа, қауіпсіздік және тестілеу

- [docs/quality.md](docs/quality.md) — Strategy үлгісі және SOLID, STRIDE қауіптер моделі (6 қауіп және қорғаныс шаралары), өлшенетін өнімділік талаптары.
- [docs/tests.md](docs/tests.md) — 18 тест жағдайы (9 негативті), экран атаулары diagrams/ui файлдарымен сәйкес.

## Курстық жоба (ЕГЖ): «Талаптан прототипке дейін»

ActivityMind — жеке өнімділікті бақылау веб-платформасы: тапсырмалар, фокус-таймер, әдеттер,
компьютердегі белсенділікті автоматты есепке алу (Desktop Agent), аналитика және ереже/AI негізіндегі ұсыныстар.

Стек: Laravel 13 (PHP 8.3), Blade + Tailwind + Alpine.js + Chart.js, MySQL (тесттерде SQLite),
Python Desktop Agent (Windows, SQLite буфер), Python AI Analyzer (Flask, pandas, scikit-learn).

### Папка құрылымы

| Жол | Мазмұны |
|---|---|
| `ЕГЖ 2 Муталипов Алихан.docx` | Есеп (қазақ тілінде, Times New Roman 14) |
| `diagrams/01…05-*` | Диаграммалар (жоғарыдағы 1–6 бөлімдер) |
| `diagrams/05_*`, `06_*`, `10_*` | ЕГЖ диаграммалары (төменде) |
| `diagrams/ui/*.png` | 15 экран + дизайн-жүйе (7-бөлім) |
| `docs/quality.md`, `docs/tests.md` | Сапа, STRIDE, тест жағдайлары (8-бөлім) |
| `db/schema.sql` | 10 кесте, 3NF, шектеулер, индекстер, әр кестеде 5–11 жазба |
| `db/queries.sql` | 8 сұрау (JOIN, GROUP BY, терезе функциясы, идемпотентті INSERT) |
| `db/run_db.py`, `db/results.txt` | SQLite-та іске қосу скрипті және нәтижелер |
| `prototype.txt` | Figma сілтемесі және импорт нұсқаулығы |
| `prototype/design-system.html` | Мини дизайн-жүйе (токендер, компоненттер) |
| `code/Recommendations/` | SOLID түзетуі: Strategy үлгісінің PHP қаңқасы + unit-тест |
| `usability_form.docx` | Юзабилити-тест бланкі (2 қатысушы: бақылаушы парағы + SUS) |
| `ActivityMind.cmd` | Қосымшаны бір рет басып іске қосу (`-wifi` — Wi-Fi желісі үшін, `-stop` — тоқтату) |
| `src/` | Қосымшаның коды: Laravel веб-платформасы, `ai-module/`, `desktop-agent/`, `docs/` ([README](src/README.md)) |

### ЕГЖ диаграммалары

#### Sequence: агент деректерін идемпотентті қабылдау («қиын жер»)

![Agent sync](diagrams/05_sequence_agent_sync.png)

#### Sequence: ұсыныстарды генерациялау

![Recommendations](diagrams/06_sequence_recommendations.png)

#### SOLID түзетуі: дейін / кейін (Strategy үлгісі)

![SOLID Strategy](diagrams/10_solid_strategy.png)

### Іске қосу

```powershell
# Деректер қоры (SQLite)
cd db
python run_db.py
```

Қосымша (`src/` папкасында): `php artisan migrate --seed`, `npm run build`, `php artisan serve`; тесттер — `php artisan test`.
Немесе түбірдегі `ActivityMind.cmd` файлын екі рет басыңыз.
