"""
Тексты советов на трёх языках интерфейса сайта: ru, kk, en.

Методы анализатора передают сюда только числа, поэтому во всех языках одни и те же значения.
Новый вывод = новый ключ в RU, KK и EN (полноту проверяет tests/test_messages.py).
"""
from __future__ import annotations

LANGS = ("ru", "kk", "en")


def _comma(x: float, digits: int = 1) -> str:
    return f"{x:.{digits}f}".replace(".", ",")


def _point(x: float, digits: int = 1) -> str:
    return f"{x:.{digits}f}"


def _times_ru(n: int) -> str:
    """'1 раз', '2 раза', '5 раз', '22 раза'."""
    if n % 10 in (2, 3, 4) and n % 100 not in (12, 13, 14):
        return f"{n} раза"
    return f"{n} раз"


def _times_en(n: int) -> str:
    return "once" if n == 1 else f"{n} times"


def _pct(share: float) -> int:
    return round(share * 100)


# --------------------------------------------------------------------------- русский

_RU_DAT = ["понедельникам", "вторникам", "средам", "четвергам", "пятницам", "субботам", "воскресеньям"]
_RU_NOM = ["понедельник", "вторник", "среда", "четверг", "пятница", "суббота", "воскресенье"]

_RU_REASONS = {
    "habit_ratio": lambda a, b: f"выполняете {_pct(a)}% привычек против {_pct(b)}%",
    "tasks_done": lambda a, b: f"закрываете в среднем {_comma(a)} задачи против {_comma(b)}",
    "rest_share": lambda a, b: f"тратите на развлечения {_pct(a)}% времени за компьютером против {_pct(b)}%",
    "switch_rate": lambda a, b: f"переключаетесь между программами {_times_ru(round(a))} в час против {round(b)}",
}

RU = {
    "trend_up": lambda p: f"Фокус растёт примерно на {p['minutes']} мин в день (линейная регрессия по {p['days']} дням, "
                          f"R² = {_comma(p['r2'], 2)}). "
                          "Зафиксируйте, что помогает в эти дни — время, место, формат задач, — и повторяйте.",
    "trend_down": lambda p: f"Фокус снижается примерно на {p['minutes']} мин в день (линейная регрессия по {p['days']} дням, "
                            f"R² = {_comma(p['r2'], 2)}). "
                            "Проверьте причины: перегрузка, сбитый режим или слишком крупные задачи. "
                            "Вернуться в ритм проще, начав с одной сессии по 25–30 минут.",
    "weekday_weak": lambda p: f"По {_RU_DAT[p['weekday']]} ваш фокус в среднем на {p['pct']}% ниже обычного. "
                              "Планируйте на эти дни меньше сложных задач, а важное переносите на сильные дни.",
    "weekday_strong": lambda p: f"Ваш лучший день — {_RU_NOM[p['weekday']]}: фокус в среднем на {p['pct']}% выше обычного. "
                                "Ставьте на него самые сложные задачи.",
    "unstable_rhythm": lambda p: f"Объём работы по дням сильно скачет: от {_comma(p['low'])} до {_comma(p['high'])} ч. "
                                 "Стабильная ежедневная планка (например, 45 минут) даёт больше, чем редкие марафоны.",
    "habits_boost": lambda p: f"В дни, когда вы выполняете больше половины привычек, фокус в среднем на {p['pct']}% выше "
                              f"({_comma(p['high'])} ч против {_comma(p['low'])} ч). "
                              "Привычки работают как разгон — сохраняйте их даже в загруженные дни.",
    "time_without_results": lambda p: "Вы много работаете, но почти не закрываете задачи. Разбейте крупные задачи на шаги "
                                      "по 30–60 минут и отмечайте каждый выполненный шаг — прогресс станет заметнее.",
    "peak_hours": lambda p: f"Пик вашего фокуса — с {p['start']:02d}:00 до {p['start'] + 3:02d}:00: на эти три часа приходится "
                            f"{_pct(p['share'])}% всего времени за {p['days']} дн. Ставьте самые сложные задачи в это окно, "
                            "а почту и мелкие дела — на остальное время.",
    "late_work": lambda p: f"Около {_pct(p['share'])}% фокуса приходится на время с 22:00 до 05:00. "
                           "Поздняя работа сбивает сон и снижает фокус на следующий день — попробуйте переносить её на утро.",
    "distraction": lambda p: f"По данным агента {_pct(p['share'])}% времени за компьютером уходит на развлечения "
                             f"(видео, соцсети, игры) — в среднем {_comma(p['per_day'])} ч в день. "
                             "Закрывайте такие вкладки на время фокус-сессий и оставляйте их на перерывы.",
    "frequent_switching": lambda p: f"Вы переключаетесь между программами примерно {_times_ru(p['rate'])} в час. Частые "
                                    "переключения дробят внимание: на время сессии закройте лишние окна и отключите "
                                    "уведомления.",
    "good_balance": lambda p: f"Хороший баланс: {_pct(p['share'])}% времени за компьютером — работа и учёба, "
                              "а развлечения занимают немного. Так держать.",
    "day_clusters": lambda p: f"Модель KMeans разделила ваши {p['days']} активных дней на "
                              f"{ {2: 'два типа', 3: 'три типа'}[p['kinds']] } (силуэт {_comma(p['silhouette'], 2)}). "
                              f"В самых продуктивных днях ({p['top_days']} дн., {_comma(p['top_h'])} ч фокуса против "
                              f"{_comma(p['other_h'])} ч) вы "
                              f"{' и '.join(_RU_REASONS[c](a, b) for c, a, b in p['reasons'])}. "
                              "Старайтесь повторять эти условия.",
}

# --------------------------------------------------------------------------- қазақша

_KK_DAY = ["дүйсенбі", "сейсенбі", "сәрсенбі", "бейсенбі", "жұма", "сенбі", "жексенбі"]

_KK_REASONS = {
    "habit_ratio": lambda a, b: f"әдеттердің {_pct(a)}%-ын орындайсыз (қалған күндері {_pct(b)}%)",
    "tasks_done": lambda a, b: f"орта есеппен {_comma(a)} тапсырма аяқтайсыз (қалған күндері {_comma(b)})",
    "rest_share": lambda a, b: f"компьютердегі уақыттың {_pct(a)}%-ын ойын-сауыққа жұмсайсыз (қалған күндері {_pct(b)}%)",
    "switch_rate": lambda a, b: f"бағдарламалар арасында сағатына {round(a)} рет ауысасыз (қалған күндері {round(b)} рет)",
}

KK = {
    "trend_up": lambda p: f"Фокус күніне шамамен {p['minutes']} минутқа өсіп келеді ({p['days']} күн бойынша сызықтық "
                          f"регрессия, R² = {_comma(p['r2'], 2)}). "
                          "Бұл күндері не көмектесетінін белгілеп алыңыз (уақыт, орын, тапсырма түрі) және соны қайталаңыз.",
    "trend_down": lambda p: f"Фокус күніне шамамен {p['minutes']} минутқа төмендеп барады ({p['days']} күн бойынша сызықтық "
                            f"регрессия, R² = {_comma(p['r2'], 2)}). "
                            "Себебін іздеңіз: шамадан тыс жүктеме, бұзылған күн тәртібі немесе тым ірі тапсырмалар. "
                            "Ырғаққа 25–30 минуттық бір сессиядан бастап оралу оңайырақ.",
    "weekday_weak": lambda p: f"{_KK_DAY[p['weekday']].capitalize()} күндері фокусыңыз әдеттегіден орта есеппен {p['pct']}% төмен. "
                              "Бұл күндерге күрделі тапсырмаларды азырақ жоспарлап, маңыздыларын күшті күндерге ауыстырыңыз.",
    "weekday_strong": lambda p: f"Ең жақсы күніңіз – {_KK_DAY[p['weekday']]}: фокус әдеттегіден орта есеппен {p['pct']}% жоғары. "
                                "Ең күрделі тапсырмаларды осы күнге қойыңыз.",
    "unstable_rhythm": lambda p: f"Жұмыс көлемі күннен күнге қатты өзгереді: {_comma(p['low'])} сағаттан {_comma(p['high'])} "
                                 "сағатқа дейін. Күнделікті тұрақты меже (мысалы, 45 минут) сирек марафоннан көбірек нәтиже береді.",
    "habits_boost": lambda p: f"Әдеттердің кемінде жартысын орындаған күндері фокус орта есеппен {p['pct']}% жоғары "
                              f"({_comma(p['high'])} сағ, қалған күндері {_comma(p['low'])} сағ). "
                              "Әдеттер жұмысқа кірісуге көмектеседі, сондықтан оларды тығыз күндері де сақтаңыз.",
    "time_without_results": lambda p: "Көп жұмыс істейсіз, бірақ тапсырмаларды сирек аяқтайсыз. Ірі тапсырмаларды 30–60 минуттық "
                                      "қадамдарға бөліп, әр орындалған қадамды белгілеңіз: ілгерілеу анығырақ көрінеді.",
    "peak_hours": lambda p: f"Фокусыңыздың шыңы – {p['start']:02d}:00 мен {p['start'] + 3:02d}:00 аралығы: {p['days']} күндегі "
                            f"барлық уақыттың {_pct(p['share'])}%-ы осы үш сағатқа келеді. Ең күрделі тапсырмаларды осы "
                            "аралыққа, ал пошта мен ұсақ істерді қалған уақытқа қойыңыз.",
    "late_work": lambda p: f"Фокустың шамамен {_pct(p['share'])}%-ы 22:00 мен 05:00 аралығына келеді. "
                           "Түнгі жұмыс ұйқыны бұзып, келесі күнгі фокусты төмендетеді. Оны таңға ауыстырып көріңіз.",
    "distraction": lambda p: f"Агент деректері бойынша компьютердегі уақыттың {_pct(p['share'])}%-ы ойын-сауыққа (бейне, "
                             f"әлеуметтік желі, ойын) кетеді, күніне орта есеппен {_comma(p['per_day'])} сағ. "
                             "Фокус-сессия кезінде мұндай қойындыларды жауып, үзіліске қалдырыңыз.",
    "frequent_switching": lambda p: f"Бағдарламалар арасында сағатына шамамен {p['rate']} рет ауысасыз. Жиі ауысу зейінді бөледі: "
                                    "сессия кезінде артық терезелерді жауып, хабарландыруларды өшіріңіз.",
    "good_balance": lambda p: f"Жақсы тепе-теңдік: компьютердегі уақыттың {_pct(p['share'])}%-ы жұмыс пен оқуға жұмсалады, "
                              "ойын-сауық аз. Осылай жалғастырыңыз.",
    "day_clusters": lambda p: f"KMeans моделі {p['days']} белсенді күніңізді { {2: 'екі', 3: 'үш'}[p['kinds']] } түрге бөлді "
                              f"(силуэт {_comma(p['silhouette'], 2)}). Ең өнімді {p['top_days']} күнде (фокус "
                              f"{_comma(p['top_h'])} сағ, қалғандарында {_comma(p['other_h'])} сағ) "
                              f"{' және '.join(_KK_REASONS[c](a, b) for c, a, b in p['reasons'])}. "
                              "Осы жағдайларды қайталауға тырысыңыз.",
}

# --------------------------------------------------------------------------- english

_EN_DAY = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]

_EN_REASONS = {
    "habit_ratio": lambda a, b: f"complete {_pct(a)}% of your habits versus {_pct(b)}%",
    "tasks_done": lambda a, b: f"finish {_point(a)} tasks on average versus {_point(b)}",
    "rest_share": lambda a, b: f"spend {_pct(a)}% of computer time on entertainment versus {_pct(b)}%",
    "switch_rate": lambda a, b: f"switch between apps {_times_en(round(a))} an hour versus {round(b)}",
}

EN = {
    "trend_up": lambda p: f"Your focus is growing by about {p['minutes']} min a day (linear regression over {p['days']} days, "
                          f"R² = {_point(p['r2'], 2)}). Note what helps on these days (time, place, type of task) and repeat it.",
    "trend_down": lambda p: f"Your focus is falling by about {p['minutes']} min a day (linear regression over {p['days']} days, "
                            f"R² = {_point(p['r2'], 2)}). Look for the cause: overload, a broken routine or tasks that are too big. "
                            "It is easier to get back on track with a single 25–30 minute session.",
    "weekday_weak": lambda p: f"On {_EN_DAY[p['weekday']]}s your focus is {p['pct']}% below your average. "
                              "Plan fewer hard tasks for these days and move important work to your strong days.",
    "weekday_strong": lambda p: f"Your best day is {_EN_DAY[p['weekday']]}: focus is {p['pct']}% above your average. "
                                "Schedule your hardest tasks for it.",
    "unstable_rhythm": lambda p: f"Your workload varies a lot from day to day: from {_point(p['low'])} to {_point(p['high'])} h. "
                                 "A steady daily minimum (45 minutes, for example) gives more than rare marathons.",
    "habits_boost": lambda p: f"On days when you complete at least half of your habits, focus is {p['pct']}% higher on average "
                              f"({_point(p['high'])} h versus {_point(p['low'])} h). "
                              "Habits help you get started, so keep them even on busy days.",
    "time_without_results": lambda p: "You work a lot but rarely finish tasks. Split big tasks into 30–60 minute steps "
                                      "and mark each finished step: your progress will be easier to see.",
    "peak_hours": lambda p: f"Your focus peaks between {p['start']:02d}:00 and {p['start'] + 3:02d}:00: these three hours hold "
                            f"{_pct(p['share'])}% of all focus time over {p['days']} days. Put your hardest tasks there "
                            "and leave email and small jobs for the rest of the day.",
    "late_work": lambda p: f"About {_pct(p['share'])}% of your focus time falls between 22:00 and 05:00. "
                           "Late work disrupts sleep and lowers focus the next day. Try moving it to the morning.",
    "distraction": lambda p: f"According to the agent, {_pct(p['share'])}% of your computer time goes to entertainment "
                             f"(video, social media, games), {_point(p['per_day'])} h a day on average. "
                             "Close these tabs during focus sessions and keep them for breaks.",
    "frequent_switching": lambda p: f"You switch between apps about {_times_en(p['rate'])} an hour. Frequent switching splits your "
                                    "attention: close extra windows and turn off notifications during a session.",
    "good_balance": lambda p: f"Good balance: {_pct(p['share'])}% of your computer time is work and study, "
                              "and entertainment takes little. Keep it up.",
    "day_clusters": lambda p: f"The KMeans model split your {p['days']} active days into "
                              f"{ {2: 'two', 3: 'three'}[p['kinds']] } types (silhouette {_point(p['silhouette'], 2)}). "
                              f"On your {p['top_days']} most productive days ({_point(p['top_h'])} h of focus versus "
                              f"{_point(p['other_h'])} h) you "
                              f"{' and '.join(_EN_REASONS[c](a, b) for c, a, b in p['reasons'])}. "
                              "Try to repeat these conditions.",
}

MESSAGES = {"ru": RU, "kk": KK, "en": EN}
REASONS = {"ru": _RU_REASONS, "kk": _KK_REASONS, "en": _EN_REASONS}


def render(name: str, **params) -> dict[str, str]:
    """Текст совета на всех языках: {"ru": ..., "kk": ..., "en": ...}."""
    return {lang: MESSAGES[lang][name](params) for lang in LANGS}
