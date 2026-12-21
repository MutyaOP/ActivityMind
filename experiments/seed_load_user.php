<?php
// Жергілікті дерекқорға жүктеме сынағының пайдаланушысын қосады. src/ қапшығынан: php seed_load_user.php
require __DIR__.'/vendor/autoload.php';
$app = require __DIR__.'/bootstrap/app.php';
$app->make(Illuminate\Contracts\Console\Kernel::class)->bootstrap();

use App\Models\{Category, Device, Task, TimeEntry, User};
use Illuminate\Support\Facades\DB;

if (! app()->environment('local')) { exit("Тек APP_ENV=local ортасында іске қосылады.\n"); }
$user = User::updateOrCreate(['email' => 'load@test.local'], ['name' => 'Load', 'password' => 'password', 'timezone' => 'Asia/Almaty']);
$user->forceFill(['email_verified_at' => now()])->save();
Task::where('user_id', $user->id)->delete();
TimeEntry::where('user_id', $user->id)->delete();
$cats = Category::whereNull('user_id')->pluck('id')->all();
$now = now();
mt_srand(7);
$rows = [];
for ($i = 0; $i < 1000; $i++) {
    $done = $i % 3 === 0;
    $rows[] = ['user_id' => $user->id, 'category_id' => $cats[array_rand($cats)], 'title' => "Task $i",
        'priority' => ['low', 'medium', 'high'][$i % 3], 'status' => $done ? 'done' : 'todo',
        'due_date' => $now->copy()->addDays(mt_rand(-30, 30))->toDateString(),
        'completed_at' => $done ? $now->copy()->subDays(mt_rand(0, 60)) : null, 'created_at' => $now, 'updated_at' => $now];
}
foreach (array_chunk($rows, 500) as $part) { DB::table('tasks')->insert($part); }
$rows = [];
for ($i = 0; $i < 10000; $i++) {
    $start = $now->copy()->subMinutes(mt_rand(60, 365 * 24 * 60));
    $sec = mt_rand(300, 5400);
    $rows[] = ['user_id' => $user->id, 'category_id' => $cats[array_rand($cats)], 'started_at' => $start,
        'ended_at' => $start->copy()->addSeconds($sec), 'duration_sec' => $sec, 'created_at' => $now, 'updated_at' => $now];
}
foreach (array_chunk($rows, 1000) as $part) { DB::table('time_entries')->insert($part); }
Device::where('user_id', $user->id)->delete();
$device = Device::create(['user_id' => $user->id, 'name' => 'LoadPC', 'platform' => 'windows']);
file_put_contents(__DIR__.'/load_token.txt', $device->rotateToken());
echo "Дайын: 1000 тапсырма, 10000 уақыт жазбасы. Токен load_token.txt файлында.\n";
