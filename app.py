from flask import Flask, request, render_template

# Initialize the Flask application
app = Flask(__name__)

# --- LOAD MODELS/FILES HERE ---
# e.g., model = pickle.load(open("D:\DSA- sept\Exit_exam\eurovision_model.pkl,rb"))

@app.route('/')
def home():
    """Renders the main page (index.html)."""
    # Pass an empty string so the template doesn't error on first load
    return render_template('index.html', prediction_text='')

@app.route('/predict', methods=['POST'])
def predict():
    """Receives form data, makes a prediction, and returns it."""
    
    try:
         the data and make a prediction ---
        danceability = float(request.form['danceability'])
        energy = float(request.form['energy'])

        song_english = request.form['english']
        group_solo = request.form['group']

        # 2. Convert categorical inputs
        song_english = 1 if song_english == "Yes" else 0
        group_solo = 1 if group_solo == "Group" else 0

        # 3. Create input array
        input_data = np.array([[song_english, group_solo, danceability, energy]])

        # 4. Predict
        prediction = model.predict(input_data)

        output = round(prediction[0],2)

        prediction_text = f"Predicted Eurovision Points: {output}"

    except Exception as e:
        prediction_text = f"Error: {e}"

        output = "Prediction Result"
        prediction_text = f"The result is: {output}"

    except Exception as e:
        prediction_text = f"An error occurred: {e}"

    # --- 3. Render the page again with the prediction ---
    return render_template('index.html', prediction_text=prediction_text)

if __name__ == "__main__":
    app.run(debug=True)