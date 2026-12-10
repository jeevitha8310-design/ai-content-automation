
from datetime import date

today = date.today()
day_number = today.toordinal()

content_ideas = {
    "AI Cooking": [
        "Easy 5-minute breakfast recipe",
        "Crispy street food at home",
        "Delicious mango dessert",
        "Quick dinner recipe"
    ],
    "Women's Fashion": [
        "5 elegant everyday outfit combinations",
        "How to style wide-leg jeans",
        "Best classy colour combinations",
        "Casual outfits with oversized tops"
    ],
    "Men's Fashion": [
        "Best shirt and straight-pant combinations",
        "Smart casual outfit ideas",
        "How to style navy trousers",
        "Classy everyday outfit combinations"
    ]
}

plan = []
plan.append(f"DAILY VIDEO PLAN - {today}")
plan.append("=" * 40)

for channel, ideas in content_ideas.items():
    start = (day_number * 2) % len(ideas)

    plan.append("")
    plan.append(channel.upper())

    for i in range(2):
        idea = ideas[(start + i) % len(ideas)]
        plan.append(f"{i + 1}. {idea}")

with open("content_plan.txt", "w", encoding="utf-8") as file:
    file.write("\n".join(plan))

print("\n".join(plan))
print("\nContent plan saved successfully!")

