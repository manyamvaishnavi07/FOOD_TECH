from flask import flask, render_template, request, jsonify

app = Flask(__name__)

# -------------------------------
# 📊 STANDARD DATASET
# -------------------------------
STANDARD_RECIPES = {
    "chicken biryani": {
        "rice": 500,
        "chicken": 300,
        "oil": 50,
        "spices": 40
    }
}

# -------------------------------
# 🧠 MODEL LOGIC
# -------------------------------
def analyze_recipe(dish_name, user_ingredients):
    dish_name = dish_name.lower()

    if dish_name not in STANDARD_RECIPES:
        return {"error": "Dish not found"}

    standard = STANDARD_RECIPES[dish_name]

    analysis = {}
    suggestions = []
    deviations = []
    perfect_count = 0

    for ing, std_val in standard.items():
        user_val = user_ingredients.get(ing, 0)

        deviation = ((user_val - std_val) / std_val) * 100
        deviations.append(abs(deviation))

        if -5 <= deviation <= 5:
            status = "Perfect"
            perfect_count += 1
        elif deviation > 5:
            status = f"High (+{round(deviation,2)}%)"
            suggestions.append(f"Reduce {ing} by {round(deviation,2)}%")
        else:
            status = f"Low ({round(deviation,2)}%)"
            suggestions.append(f"Increase {ing} by {abs(round(deviation,2))}%")

        analysis[ing] = status

    avg_dev = sum(deviations) / len(deviations) if deviations else 0.0
    
    score_val = 10.0 - (avg_dev / 10.0)
    score = 10.0 if score_val > 10.0 else (0.0 if score_val < 0.0 else score_val)
    
    consistency = (perfect_count / len(standard)) * 100 if standard else 0.0

    return {
        "score": round(float(score), 2),
        "consistency": round(float(consistency), 2),
        "analysis": analysis,
        "suggestions": suggestions,
        "optimized": standard
    }

# -------------------------------
# 🌐 ROUTES
# -------------------------------
@app.route('/')
def home():
    return render_template("index.html")

@app.route('/analyze', methods=['POST'])
def analyze():
    data = request.json
    dish = data['dish']
    ingredients = data['ingredients']

    result = analyze_recipe(dish, ingredients)
    return jsonify(result)

# -------------------------------
# 🚀 RUN
# -------------------------------
if __name__ == '__main__':
    app.run(debug=True)