import re

def analyze_password(password: str, name: str, dob: str):
    reasons = []
    name_lower = name.lower()
    password_lower = password.lower()

    name_translit = name_lower.replace("і", "i").replace("ї", "i").replace("й", "i").replace("в", "v").replace("а", "a").replace("н", "n")
    if name_lower in password_lower or name_translit in password_lower:
        reasons.append(f"Пароль містить ім'я або його транслітерацію: '{name}'")

    dob_digits = re.sub(r'\D', '', dob)
    dob_parts = [dob_digits, dob_digits[-2:], dob_digits[:2], dob_digits[2:4]]
    for part in dob_parts:
        if part and part in password:
            reasons.append("Пароль містить частину дати народження")

    length_score = min(len(password) / 2, 5)
    variety_score = sum(bool(re.search(p, password)) for p in [r'[a-z]', r'[A-Z]', r'\d', r'[^a-zA-Z\d]'])
    total_score = length_score + variety_score

    penalty = len(reasons)
    score = max(1, min(10, int(total_score - penalty)))

    recommendations = []
    if any(word in password_lower for word in [name_lower, name_translit]):
        recommendations.append("Не використовуйте своє ім’я в паролі.")
    if any(part in password for part in dob_parts):
        recommendations.append("Не використовуйте дату народження в паролі.")
    if not re.search(r'[A-Z]', password):
        recommendations.append("Додайте великі літери.")
    if not re.search(r'\d', password):
        recommendations.append("Додайте цифри.")
    if not re.search(r'[^a-zA-Z\d]', password):
        recommendations.append("Додайте спеціальні символи (!, @, # тощо).")
    if len(password) < 12:
        recommendations.append("Збільшіть довжину пароля хоча б до 12 символів.")

    print("\n=== РЕЗУЛЬТАТ АНАЛІЗУ ===")
    print(f"Оцінка безпеки: {score}/10")
    print("Виявлені проблеми:")
    if reasons:
        for r in reasons:
            print(" -", r)
    else:
        print(" - Персональні дані не виявлені")

    print("\nРекомендації:")
    for rec in recommendations:
        print(" -", rec)

if __name__ == "__main__":
    name = input("Введіть ваше ім'я: ")
    dob = input("Введіть вашу дату народження (у форматі ДД.ММ.РРРР): ")
    password = input("Введіть пароль для перевірки: ")
    analyze_password(password, name, dob)