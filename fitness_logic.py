def calculate_bmi(height, weight):
    height_m = height / 100
    bmi = weight / (height_m ** 2)
    if bmi < 18.5:
        category = "Underweight"
    elif bmi < 25:
        category = "Normal"
    elif bmi < 30:
        category = "Overweight"
    else:
        category = "Obese"
    return bmi, category

def generate_plan(goal):
    if goal == "Weight Loss":
        return {
            "workout": "Cardio 30 mins/day + Light strength training 3 days/week.",
            "diet": "High protein, low carbs, avoid sugar, drink 3L water/day."
        }
    elif goal == "Muscle Gain":
        return {
            "workout": "Weight training 5 days/week + protein supplements.",
            "diet": "High protein diet, calorie surplus, eat every 3 hours."
        }
    else:
        return {
            "workout": "Moderate exercise 4 days/week + yoga/stretching.",
            "diet": "Balanced diet with fruits, veggies, and lean protein."
        }
