import asyncio
import time


async def classify(text):
    await asyncio.sleep(1)
    lower = text.lower()
    if "cancel" in lower:
        label = "cancel"
    elif "appointment" in lower:
        label = "book"
    else:
        label = "other"
    return text, label


async def main():
    messages = [
        "Kal appointment chahiye",
        "Mera appointment cancel kar do",
        "Clinic ka time kya hai?",
        "Parson ke liye appointment book karo",
        "Fees kitni hai?",
    ]

    start = time.time()
    results = await asyncio.gather(*(classify(m) for m in messages))

    for text, label in results:
        print(label, "<-", text)
    print("Waqt:", round(time.time() - start, 1), "second")


asyncio.run(main())
