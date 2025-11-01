from flask import Flask, render_template

# Initialize the Flask app, specifying the folders (though the defaults are often 'templates' and 'static')
app = Flask(__name__, template_folder='template', static_folder='static')

# --- Existing Routes ---

@app.route('/')
def home():
    # Renders the main page (home.html), which is the one you provided.
    return render_template('home.html')

@app.route('/about')
def about():
    # Renders the About Us page. Note: Ensure your file is named 'about us.html'
    return render_template('about us.html')

@app.route('/contact')
def contact():
    # Renders the Contact page.
    return render_template('contact.html')

@app.route('/product')
def product():
    # Renders the Product page.
    return render_template('product.html')

# --- New/Fixed Routes for Navigation ---

@app.route('/login')
def login():
    # FIX: Added the missing route for the /login link.
    # You'll need to create a 'login.html' file in your 'template' directory.
    return render_template('login.html')

@app.route('/records')
def records():
    # FIX: Added the missing route for the /records link.
    # You'll need to create a 'records.html' file in your 'template' directory.
    return render_template('records.html')

# --- Run Application ---

if __name__ == '__main__':
    # Running in debug mode is good for development
    app.run(debug=True)