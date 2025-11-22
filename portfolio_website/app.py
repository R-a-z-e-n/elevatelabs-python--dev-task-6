from flask import Flask, render_template, request, jsonify
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-here'

# Route for the home/index page
@app.route('/')
def index():
    return render_template('index.html')

# Route for the portfolio page
@app.route('/portfolio')
def portfolio():
    projects = [
        {
            'title': 'Project 1: E-Commerce Platform',
            'description': 'Built a full-stack e-commerce application with Python Flask and JavaScript',
            'technologies': 'Flask, SQLAlchemy, HTML/CSS, JavaScript',
            'link': '#'
        },
        {
            'title': 'Project 2: Weather App',
            'description': 'Real-time weather application using OpenWeatherMap API',
            'technologies': 'Python, Flask, API Integration, Bootstrap',
            'link': '#'
        },
        {
            'title': 'Project 3: Task Management System',
            'description': 'Collaborative task management tool with user authentication',
            'technologies': 'Flask, SQLite, Jinja2, CSS',
            'link': '#'
        },
        {
            'title': 'Project 4: Data Visualization Dashboard',
            'description': 'Interactive dashboard for data analysis and visualization',
            'technologies': 'Flask, Pandas, Matplotlib, JavaScript',
            'link': '#'
        }
    ]
    return render_template('portfolio.html', projects=projects)

# Route for the about page
@app.route('/about')
def about():
    return render_template('about.html')

# Route for handling contact form submissions
@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        # Get form data
        name = request.form.get('name')
        email = request.form.get('email')
        subject = request.form.get('subject')
        message = request.form.get('message')
        
        # Validate form data
        if not all([name, email, subject, message]):
            return jsonify({'status': 'error', 'message': 'All fields are required'}), 400
        
        # In a real application, you would send an email here
        # For now, we'll just save to a file or database
        print(f"Contact Form Submission:")
        print(f"Name: {name}")
        print(f"Email: {email}")
        print(f"Subject: {subject}")
        print(f"Message: {message}")
        print("-" * 50)
        
        return jsonify({
            'status': 'success',
            'message': f'Thank you {name}! Your message has been received. We will get back to you soon.'
        }), 200
    
    return render_template('contact.html')

# Error handlers
@app.errorhandler(404)
def not_found(error):
    return render_template('404.html'), 404

@app.errorhandler(500)
def internal_error(error):
    return render_template('500.html'), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
