<?php

namespace Tests\Feature;

use App\Models\Habit;
use App\Models\HabitLog;
use App\Models\Recommendation;
use App\Models\Task;
use App\Models\TimeEntry;
use App\Models\User;
use App\Services\RecommendationService;
use Illuminate\Foundation\Testing\RefreshDatabase;
use Illuminate\Support\Facades\Http;
use Tests\TestCase;

/** Советы хранятся на трёх языках и показываются на языке интерфейса. */
class RecommendationTranslationTest extends TestCase
{
    use RefreshDatabase;

    private const TZ = 'Asia/Almaty';

    private function user(string $locale = 'ru'): User
    {
        $user = User::factory()->create(['role' => 'user', 'timezone' => self::TZ]);
        $user->forceFill(['locale' => $locale])->save();

        return $user;
    }

    private function rec(User $user, string $key): Recommendation
    {
        return Recommendation::where('user_id', $user->id)->where('rule_key', 'like', $key.'%')->firstOrFail();
    }

    private function assertTranslated(Recommendation $rec): void
    {
        $this->assertSame(['ru', 'kk', 'en'], array_keys($rec->texts));
        $this->assertSame($rec->text, $rec->texts['ru']);
        $this->assertMatchesRegularExpression('/[әғқңөұүһі]/u', $rec->texts['kk'], $rec->rule_key);
        foreach ($rec->texts as $text) {
            $this->assertDoesNotMatchRegularExpression('/:[a-z]+/', $text, $rec->rule_key);
        }
    }

    /** Все строки правил есть в словарях: без перевода Laravel молча вернул бы русский текст. */
    public function test_every_rule_text_has_translations(): void
    {
        $source = file_get_contents(app_path('Services/RecommendationService.php'));
        preg_match_all("/'([^'\\n]*[а-яё][^'\\n]{40,})'/u", $source, $m);
        $this->assertCount(16, $m[1]);

        foreach (['kk', 'en'] as $locale) {
            $dictionary = json_decode(file_get_contents(lang_path("{$locale}.json")), true);
            foreach ($m[1] as $text) {
                $this->assertArrayHasKey($text, $dictionary, $locale);
            }
        }
    }

    public function test_saved_advice_follows_the_interface_language(): void
    {
        $user = $this->user('kk');
        Task::create(['user_id' => $user->id, 'title' => 'T', 'due_date' => now(self::TZ)->subDays(2)->toDateString()]);

        $this->actingAs($user)->get('/recommendations')->assertOk()
            ->assertSee('Мерзімі өткен тапсырмалар бар (1).')->assertDontSee('Есть просроченные задачи');
        $this->actingAs($user)->get('/dashboard')->assertOk()->assertSee('Мерзімі өткен тапсырмалар бар (1).');

        $user->forceFill(['locale' => 'en'])->save();
        $this->actingAs($user)->get('/recommendations')->assertOk()->assertSee('You have overdue tasks (1).');

        $user->forceFill(['locale' => 'ru'])->save();
        $this->actingAs($user)->get('/recommendations')->assertOk()->assertSee('Есть просроченные задачи (1).');
        $this->assertTranslated($this->rec($user, 'overdue_tasks'));
    }

    public function test_duration_is_written_in_each_language(): void
    {
        $user = $this->user('kk');
        $start = now(self::TZ)->subDay()->startOfDay()->addHours(10)->utc();
        TimeEntry::create(['user_id' => $user->id, 'started_at' => $start,
            'ended_at' => $start->copy()->addSeconds(7800), 'duration_sec' => 7800]);

        app(RecommendationService::class)->generate($user);

        $rec = $this->rec($user, 'long_sessions');
        $this->assertTranslated($rec);
        $this->assertStringContainsString('2 ч 10 мин', $rec->texts['ru']);
        $this->assertStringContainsString('2 сағ 10 мин', $rec->texts['kk']);
        $this->assertStringContainsString('2 h 10 min', $rec->texts['en']);
    }

    public function test_habit_title_is_kept_as_is(): void
    {
        $user = $this->user('en');
        $habit = Habit::create(['user_id' => $user->id, 'title' => 'Чтение :best', 'frequency' => 'daily', 'target_per_period' => 1, 'is_active' => true]);
        foreach (range(0, 6) as $i) {
            HabitLog::create(['habit_id' => $habit->id, 'log_date' => now(self::TZ)->subDays($i)->toDateString(), 'is_done' => true]);
        }

        app(RecommendationService::class)->generate($user);

        $rec = $this->rec($user, 'habit_streak');
        $this->assertStringContainsString('“Чтение :best” streak: 7 days in a row', $rec->texts['en']);
        $this->assertStringContainsString('«Чтение :best» әдетінің сериясы: қатарынан 7 күн.', $rec->texts['kk']);
        $this->assertStringContainsString('«Чтение :best»: 7 дн. подряд', $rec->text);
    }

    public function test_old_advice_without_translations_is_still_shown(): void
    {
        $user = $this->user('kk');
        Recommendation::create(['user_id' => $user->id, 'type' => 'other', 'text' => 'Старый совет', 'rule_key' => 'x']);

        $this->actingAs($user)->get('/recommendations')->assertOk()->assertSee('Старый совет');
    }

    public function test_ai_translations_are_saved_and_filtered(): void
    {
        config(['services.ai_analyzer.url' => 'http://ai.test/analyze']);
        Http::fake(['ai.test/*' => Http::response([
            ['key' => 'late_work', 'type' => 'break', 'text' => 'Совет', 'texts' => ['ru' => 'Совет', 'kk' => 'Кеңес', 'en' => 5, 'de' => 'Rat']],
            ['key' => 'distraction', 'type' => 'break', 'text' => 'Без переводов'],
        ])]);
        $user = $this->user('kk');

        app(RecommendationService::class)->generate($user);

        $this->assertSame(['ru' => 'Совет', 'kk' => 'Кеңес'], $this->rec($user, 'ai_late_work')->texts);
        $this->assertSame('Совет', $this->rec($user, 'ai_late_work')->localizedText('en'));
        $this->assertNull($this->rec($user, 'ai_distraction')->texts);
        $this->actingAs($user)->get('/recommendations')->assertOk()->assertSee('Кеңес')->assertSee('Без переводов');
    }
}
