# ActivityMind

Автор: Муталипов Алихан, ВТК-24-1Б

Веб-платформа, Desktop Agent және AI-модульдің коды. Жоба сипаттамасы, талаптар мен диаграммалар — [түбірдегі README](../README.md).

## Жоба құрылымы

| Жол | Мазмұны |
|---|---|
| `app/`, `resources/`, `routes/`, `database/` | Laravel веб-платформасы (тапсырмалар, таймер, әдеттер, аналитика, ұсыныстар, админ) |
| `desktop-agent/` | Windows Desktop Agent (Python, SQLite офлайн буфер) |
| `ai-module/` | AI Analyzer (Python, Flask) |
| `docs/` | API, архитектура, дерекқор, тестілеу |
| `../` (репозиторий түбірі) | Зертханалық жұмыстар мен курстық жоба: диаграммалар, SQL, прототип, есеп ([README](../README.md)) |

## Іске қосу

Барлық командалар `src/` папкасында орындалады:

```bash
cd src
composer install && npm install
cp .env.example .env && php artisan key:generate
php artisan migrate --seed
npm run build
php artisan serve
```

Демо-деректер: `php artisan activitymind:demo-data <email> --days=56 --fresh`. Тесттер: `php artisan test`.

### Бір рет басып іске қосу (Windows + XAMPP)

Репозиторий түбіріндегі `ActivityMind.cmd` — MySQL (XAMPP), сайт (`http://localhost:8000`), AI-модуль және Desktop Agent-ті бірден іске қосып, сайтты браузерде ашады. Бұрыннан жұмыс істеп тұрғаны қайта іске қосылмайды, миграциялар автоматты түрде орындалады. `ActivityMind-stop.cmd` — бәрін тоқтатады.

| Параметр | Мағынасы |
|---|---|
| `-Port 8001` | сайт басқа портта |
| `-XamppDir D:\xampp` | XAMPP басқа бумада (әйтпесе `C:\xampp` немесе `XAMPP_DIR` айнымалысы) |
| `-NoAgent`, `-NoBrowser` | агентті / браузерді іске қоспау |
| `-Lan` (`ActivityMind-wifi.cmd`) | сайтты сол Wi-Fi желісіндегі телефон мен басқа құрылғыларға ашу: брандмауэрде портқа тек жергілікті желіден рұқсат береді (Windows рұқсат сұрайды) және `http://192.168.x.x:8000` мекенжайын көрсетеді |
| `-KeepDatabase` (тек stop) | MySQL-ді тоқтатпау |

Журналдар: `src\storage\logs\launcher-*.log`. Жұмыс үстеліне белгіше: `ActivityMind.cmd` файлында тінтуірдің оң жақ батырмасы → «Отправить → Рабочий стол».
