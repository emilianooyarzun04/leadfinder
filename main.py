from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "demo_secret_key"  # ändra till något eget senare

# Dummy lead-data (du byter detta mot riktiga data senare)
dummy_leads = [
    {
        "name": "Lindströms Bygg AB",
        "city": "Göteborg",
        "email": "info@lindstromsbygg.se",
        "phone": "031-123456"
    },
    {
        "name": "Nordic Web Agency",
        "city": "Stockholm",
        "email": "contact@nordicweb.se",
        "phone": "08-654321"
    },
    {
        "name": "Café Blå",
        "city": "Malmö",
        "email": "hej@cafebla.se",
        "phone": "040-789012"
    },
]


# Språkväxling
@app.route('/lang/<language>')
def set_language(language):
    session['lang'] = language
    return redirect(url_for('home'))


@app.route('/')
def home():
    lang = session.get('lang', 'sv')
    if lang == 'en':
        return render_template('index_en.html')
    return render_template('index_sv.html')


@app.route('/generate', methods=['POST'])
def generate():
    lang = session.get('lang', 'sv')
    query = request.form.get('query')
    if lang == 'en':
        return render_template('result_en.html',
                               query=query,
                               leads=dummy_leads)
    return render_template('result_sv.html', query=query, leads=dummy_leads)


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080, debug=True)
