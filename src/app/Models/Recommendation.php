<?php

namespace App\Models;

use Illuminate\Database\Eloquent\Model;
use Illuminate\Database\Eloquent\Relations\BelongsTo;

class Recommendation extends Model
{
    public const UPDATED_AT = null;

    protected $fillable = ['user_id', 'type', 'text', 'texts', 'source', 'rule_key', 'is_read'];

    protected $casts = ['is_read' => 'boolean', 'texts' => 'array'];

    public function user(): BelongsTo { return $this->belongsTo(User::class); }

    /** Текст на языке интерфейса; если перевода нет (совет создан до появления переводов) — исходный. */
    public function localizedText(?string $locale = null): string
    {
        return $this->texts[$locale ?? app()->getLocale()] ?? $this->text;
    }
}
