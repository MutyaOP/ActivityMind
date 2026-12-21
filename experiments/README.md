# Дипломдық жобаның эксперименттері

Скрипттер дипломның 3.7 және 3.8 бөлімшелеріндегі өлшеулерді қайталайды. Оларды тек жергілікті дерекқорда іске қосыңыз: `load@test.local` сынақ пайдаланушысы жасалады.

| Файл | Қайда көшіру керек | Іске қосу |
|---|---|---|
| `evaluate_ai.py` | `src/ai-module` | `python evaluate_ai.py` (шамамен 3 минут) |
| `seed_load_user.php` | `src` | `php seed_load_user.php` |
| `load_test.py` | `src` | `python load_test.py` (сайт 8000 портында қосулы болуы керек) |
| `offline_test.py` | `src/desktop-agent` | `python offline_test.py <src/load_token.txt файлындағы токен>` |

`analyzer.py` өзгермесе, `evaluate_ai.py` әр іске қосқанда бірдей сандар береді. Беттердің жауап уақыты компьютерге байланысты.

Өлшеуден кейін `load@test.local` пайдаланушысын әкімші панелінен, көшірілген скрипттерді және `load_token.txt` файлын `src` ішінен өшіріңіз.
