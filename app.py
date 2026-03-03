import numpy as np
from flask import Flask, request, render_template
import joblib
import os

app = Flask(__name__)

# Charger le modèle
model_loaded = joblib.load("best_model.pkl")

@app.route("/")
def Home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    
    try:
        # Récupération dans le bon ordre
        features = [
            float(request.form["Pregnancies"]),
            float(request.form["Glucose"]),
            float(request.form["BloodPressure"]),
            float(request.form["SkinThickness"]),
            float(request.form["Insulin"]),
            float(request.form["BMI"]),
            float(request.form["DiabetesPedigreeFunction"]),
            float(request.form["Age"])
        ]
        
        final_features = np.array([features])
        
        prediction = model_loaded.predict(final_features)

        if prediction[0] == 1:
            result = "Le patient est diabétique"
        else:
            result = "Le patient est non diabétique"

        return render_template("index.html", prediction_text=result)

    except Exception as e:
        return render_template("index.html", prediction_text="Erreur : Vérifiez les valeurs saisies.")

if __name__ == "__main__":
    # En production on ne met pas debug=True
    #app.run(debug=True)
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)