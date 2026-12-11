from typing import Literal

from pydantic import BaseModel, ValidationError


class Intent(BaseModel):
    intent: Literal["book", "cancel", "other"]


jawabs = iter([])
fallback_count = 0


def fake_llm(text):
    return next(jawabs)


def classify(text, max_tries=3):
    global fallback_count
    for attempt in range(1, max_tries + 1):
        raw = fake_llm(text)
        try:
            return Intent.model_validate_json(raw).intent
        except ValidationError:
            print(f"  koshish {attempt} fail")
    fallback_count += 1
    return "other"


jawabs = iter(["Sure! book", '{"intent": "book"}'])
print("Message 1:", classify("Kal appointment chahiye"))

jawabs = iter(['{"intent": "cancel"}'])
print("Message 2:", classify("Appointment cancel kar do"))

jawabs = iter(["???", "???", "???"])
print("Message 3:", classify("kuch bhi"))

print("Kitni baar fallback laga:", fallback_count)
