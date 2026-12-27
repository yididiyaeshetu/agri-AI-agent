from app.service.ollama_service import ask_agricultural_ai

answer = ask_agricultural_ai(
    crop="Tomato",
    disease="Early Blight",
    confidence=0.90,
    weather={
        "temperature_c": 25,
        "humidity_percent": 80,
        "rainfall_probability": 60,
    },
    passages=[
        "Early blight in tomatoes can cause dark lesions "
        "on older leaves. Field diagnosis should be verified."
    ],
    user_question="What should I check on my plants?",
)

print("\nAGRICULTURAL AI RESPONSE:\n")
print(answer)