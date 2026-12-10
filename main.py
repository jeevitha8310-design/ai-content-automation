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
scripts = []

for channel, ideas in content_ideas.items():
    start = (day_number * 2) % len(ideas)

    for i in range(2):
        topic = ideas[(start + i) % len(ideas)]

        plan.append(f"{channel}: {topic}")

        script = f"""
CHANNEL: {channel}
TOPIC: {topic}

HOOK (0-3 seconds):
"Want to discover something amazing? Watch this!"

SCENE 1:
Visual: Show {topic}.
Voiceover: "Let's explore today's idea."

SCENE 2:
Visual: Show the main details of {topic}.
Voiceover: "Pay attention to these details and follow each step."

SCENE 3:
Visual: Show the final result or complete outfit.
Voiceover: "Here is the final result!"

ENDING:
"Follow for more ideas!"
------------------------------
"""
        scripts.append(script)

with open("content_plan.txt", "w", encoding="utf-8") as f:
    f.write("\n".join(plan))

with open("scripts.txt", "w", encoding="utf-8") as f:
    f.write("\n".join(scripts))

print("6 content ideas created.")
print("6 script drafts created.")
print("Files saved: content_plan.txt and scripts.txt")

