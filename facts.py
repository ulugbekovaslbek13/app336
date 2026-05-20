import random

faktlar = [
    "🤖 Dunyodagi birinchi dasturchi ayol kishi bo'lgan! Uning ismi Ada Lavleys.",
    "🐛 'Bug' (xatolik) so'zi tarixda birinchi marta kompyuter ichiga haqiqiy kapalak (buxoriy) kirib qolib, tizimni qotirganidan keyin paydo bo'lgan!",
    "💻 Dunyodagi eng birinchi kompyuter sichqonchasi yog'ochdan yasalgan.",
    "🌐 Internet tarmog'idagi barcha saytlarning deyarli 35% dan ortig'i WordPress-da qurilgan.",
    "🐍 Python dasturlash tili ilon nomiga emas, balki 'Monty Python' degan qiziqarli shou nomiga qo'yilgan!"
]

print("-" * 50)
print("💡 DASTURCHI UCHUN QIZIQARLI FAKT:")
print(random.choice(faktlar))
print("-" * 50)