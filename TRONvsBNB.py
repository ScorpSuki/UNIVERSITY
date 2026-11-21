
# ==================================================
# СЕМИНАР №12
# 7-НҰСҚА: BNB Chain және TRON
# P2 - Жылдамдық және масштабталу
# ==================================================


# 1. САЛМАҚТАРДЫ АНЫҚТАУ

# Әр қасиеттің маңыздылығын көрсететін салмақтар.
# P2 профилі бойынша салмақтардың қосындысы 20-ға тең.

weights = {
    "decentralization": 2,  # Децентрализация
    "security": 3,          # Қауіпсіздік
    "speed": 5,             # Жылдамдық
    "scalability": 5,       # Масштабталу
    "low_fees": 3,          # Төмен комиссия
    "ecosystem": 2          # Экожүйе
}


# 2. ПЛАТФОРМАЛАРДЫ БАҒАЛАУ

# Әр платформаға 1-ден 5-ке дейін баға беріледі.
# 5 - ең жоғары баға.

scores = {

    "BNB Chain": {
        "decentralization": 3,
        "security": 4,
        "speed": 5,
        "scalability": 5,
        "low_fees": 4,
        "ecosystem": 5
    },

    "TRON": {
        "decentralization": 2,
        "security": 4,
        "speed": 4,
        "scalability": 4,
        "low_fees": 5,
        "ecosystem": 4
    }
}


# 3. ҚАСИЕТТЕРДІҢ АТАУЛАРЫ

# Бағдарламада ағылшын тіліндегі кілттер қолданылады.
# Экранда қазақша атаулар көрсетіледі.

property_names = {
    "decentralization": "Децентрализация",
    "security": "Қауіпсіздік",
    "speed": "Жылдамдық",
    "scalability": "Масштабталу",
    "low_fees": "Төмен комиссия",
    "ecosystem": "Экожүйе"
}


# 4. САЛМАҚТЫҚ БАЛЛДЫ ЕСЕПТЕУ ФУНКЦИЯСЫ

def weighted_score(weights, platform_scores):

    # Барлық салмақтардың қосындысы
    total_weight = sum(weights.values())

    # Бастапқы жалпы балл
    total_score = 0

    # Әр қасиет бойынша есептеу
    for key in weights:

        # Салмақты бағаға көбейту
        result = weights[key] * platform_scores[key]

        # Жалпы баллға қосу
        total_score = total_score + result

    # Нормаланған баллды есептеу
    final_score = total_score / total_weight

    return final_score


# 5. БАҒДАРЛАМА ТУРАЛЫ АҚПАРАТТЫ ШЫҒАРУ

print("=" * 55)
print("       BNB CHAIN ЖӘНЕ TRON САЛЫСТЫРУ")
print("                  7-НҰСҚА")
print("=" * 55)

print("\nP2 салмақ профилі:")
print("-" * 55)

# Салмақтарды экранға шығару
for key, value in weights.items():
    print(property_names[key], ":", value)

# Салмақтардың жалпы қосындысы
print("Жалпы салмақ:", sum(weights.values()))


# 6. ӘР ПЛАТФОРМАНЫҢ БАҒАЛАРЫН ШЫҒАРУ

print("\nПЛАТФОРМАЛАРДЫҢ БАҒАЛАРЫ")
print("-" * 55)

# Әр платформа бойынша цикл
for platform_name, platform_scores in scores.items():

    print("\nПлатформа:", platform_name)

    # Әр қасиеттің бағасын шығару
    for key, value in platform_scores.items():

        print(property_names[key], ":", value)


# 7. САЛМАҚТЫҚ НӘТИЖЕЛЕРДІ ЕСЕПТЕУ

print("\nСАЛМАҚТЫҚ ЕСЕПТЕУ НӘТИЖЕСІ")
print("-" * 55)

# Нәтижелерді сақтайтын сөздік
results = {}

# Әр платформа үшін есептеу
for platform_name, platform_scores in scores.items():

    # Функцияны шақыру
    final_score = weighted_score(weights, platform_scores)

    # Нәтижені сақтау
    results[platform_name] = final_score

    # Экранға шығару
    print(platform_name, ":", round(final_score, 2), "балл")


# 8. ПЛАТФОРМАЛАРДЫ САЛЫСТЫРУ

print("\nПЛАТФОРМАЛАРДЫ САЛЫСТЫРУ")
print("-" * 55)

bnb_score = results["BNB Chain"]
tron_score = results["TRON"]

print("BNB Chain нәтижесі:", round(bnb_score, 2))
print("TRON нәтижесі:", round(tron_score, 2))

# Екі платформаның нәтижесін салыстыру
if bnb_score > tron_score:

    print("\nЖЕҢІМПАЗ: BNB Chain")

    print("BNB Chain платформасы P2 профилі бойынша тиімді.")

elif tron_score > bnb_score:

    print("\nЖЕҢІМПАЗ: TRON")

    print("TRON платформасы P2 профилі бойынша тиімді.")

else:

    print("\nНӘТИЖЕ: Екі платформа тең.")


# 9. ҚОРЫТЫНДЫ АҚПАРАТ

print("\n" + "=" * 55)
print("                    ҚОРЫТЫНДЫ")
print("=" * 55)

print("BNB Chain:", round(bnb_score, 2), "балл")
print("TRON:", round(tron_score, 2), "балл")

difference = abs(bnb_score - tron_score)

print("Айырмашылық:", round(difference, 2), "балл")

print("\nP2 профилі жылдамдық пен масштабталуға")
print("жоғары мән береді.")

print("Есептеу нәтижесі бойынша BNB Chain")
print("жоғары нәтиже көрсетті.")

print("=" * 55)
