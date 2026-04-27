from flask import Flask, render_template, request, jsonify
from logic import load_recipes, get_recommendation

app = Flask(__name__)
recipes = load_recipes()
history = [] 

@app.route('/')
def index():
    recipe = get_recommendation(recipes)
    return render_template('index.html', recipe=recipe)

@app.route('/catalog')
def catalog():
    return render_template('catalog.html', recipes=recipes)

@app.route('/history')
def history_page():
    return render_template('history.html', history=history)

@app.route('/vote', methods=['POST'])
def vote():
    data = request.json
    r_id = data.get('id')
    action = data.get('action') 
    
    for r in recipes:
        if r['id'] == r_id:
            if action == 'like':
                r['score'] += 1
                action_text = "Aimé 👍"
            elif action == 'dislike':
                r['score'] -= 1
                action_text = "Pas aimé 👎"
            
            history.insert(0, {'name': r['name'], 'action': action_text})
            break
            
    return jsonify({"status": "success"})

# AJOUTE CE BLOC ICI :
if __name__ == '__main__':
    app.run(debug=True)