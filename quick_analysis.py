from cavora_complete import analyze_passage

# قائمة الممرات للتحليل
passages = [
    (2.5, 3.0, 0.087, 0.15, 850, "ممر مثالي"),
    (3.0, 3.5, 0.090, 0.5, 1100, "ممر معتدل"),
    (4.0, 4.5, 0.080, 2.0, 2000, "ممر خطر"),
    (5.0, 6.0, 0.075, 5.0, 5000, "ممر خطر شديد")
]

for V, L, F, Q, CO2, name in passages:
    print(f"\n{'='*50}")
    print(f"تحليل: {name}")
    print(f"{'='*50}")
    analyze_passage(V, L, F, Q, CO2, name)
