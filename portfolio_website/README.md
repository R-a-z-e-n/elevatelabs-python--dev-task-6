# Portfolio Website with Flask

A professional, responsive personal portfolio website built with Python Flask, HTML, and CSS.

## Features

✨ **Complete Portfolio Website**
- Home page with hero section, skills showcase, and featured projects
- About page with professional journey and interests
- Portfolio gallery displaying all projects
- Contact form with form validation and feedback
- Professional, responsive design that works on all devices
- Navigation bar with smooth scrolling
- Error pages (404, 500)

## Project Structure

```
portfolio_website/
├── app.py                      # Main Flask application with routes
├── requirements.txt            # Python dependencies
├── README.md                   # This file
├── templates/                  # HTML templates
│   ├── base.html              # Base template with navigation and footer
│   ├── index.html             # Home page
│   ├── portfolio.html         # Portfolio/Projects page
│   ├── about.html             # About page
│   ├── contact.html           # Contact form page
│   ├── 404.html               # 404 error page
│   └── 500.html               # 500 error page
└── static/                    # Static files
    └── css/
        └── style.css          # Complete styling (1000+ lines of CSS)
```

## Installation

### Prerequisites
- Python 3.7 or higher
- pip (Python package manager)

### Setup Steps

1. **Navigate to the project directory:**
   ```bash
   cd portfolio_website
   ```

2. **Create a virtual environment (recommended):**
   ```bash
   # On Windows
   python -m venv venv
   venv\Scripts\activate
   
   # On macOS/Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the Flask application:**
   ```bash
   python app.py
   ```

5. **Open in browser:**
   - Navigate to `http://localhost:5000`
   - The application will start in debug mode

## Available Routes

| Route | Method | Description |
|-------|--------|-------------|
| `/` | GET | Home page with hero section, skills, and projects |
| `/portfolio` | GET | Portfolio/Projects gallery page |
| `/about` | GET | About page with professional journey |
| `/contact` | GET, POST | Contact form page (POST processes form) |

## Features Breakdown

### 1. Flask Routing (`app.py`)
- **Index Route (`/`)**: Home page displaying hero section, skills, and featured projects
- **Portfolio Route (`/portfolio`)**: Gallery view of all projects with descriptions
- **About Route (`/about`)**: Personal biography and professional journey
- **Contact Route (`/contact`)**: Handles both GET (display form) and POST (process submissions)
- **Error Handlers**: Custom 404 and 500 error pages

### 2. HTML Templates
- **base.html**: Base template with responsive navigation bar and footer
- **index.html**: Home page with multiple sections
- **portfolio.html**: Projects gallery with project cards
- **about.html**: Professional background and interests
- **contact.html**: Contact form with client-side validation and AJAX submission
- **404.html & 500.html**: Error pages

### 3. Styling (CSS)
- **Responsive Design**: Mobile-first approach with breakpoints at 768px and 480px
- **Modern Color Scheme**: Professional colors with good contrast
- **Animations**: Smooth transitions and hover effects
- **Grid Layouts**: Modern CSS Grid for responsive layouts
- **Form Styling**: Beautiful form inputs with focus states

## Form Features

The contact form includes:
- **Validation**: All fields are required
- **AJAX Submission**: Form submits without page reload
- **Feedback Messages**: Success and error messages displayed to user
- **Loading State**: Submit button shows loading state while processing
- **Email Validation**: HTML5 email input validation

## Customization

### Update Personal Information

Edit `templates/index.html` to add your personal details:
- Change hero title and subtitle
- Add your skills
- Update project descriptions

### Edit Contact Information

In `templates/contact.html`, update:
- Email address
- Location
- Social media links (LinkedIn, GitHub, Twitter)

### Modify Colors

Update CSS variables in `static/css/style.css`:
```css
:root {
    --primary-color: #2c3e50;      /* Main color */
    --secondary-color: #3498db;    /* Accent color */
    --accent-color: #e74c3c;       /* Highlight color */
    /* ... other variables ... */
}
```

### Add More Projects

Edit the `portfolio()` function in `app.py` to add more projects:
```python
projects = [
    {
        'title': 'Your Project Title',
        'description': 'Project description',
        'technologies': 'Tech1, Tech2, Tech3',
        'link': '#'
    },
    # Add more projects...
]
```

## Processing Contact Form Submissions

Currently, form submissions are printed to the console. To handle emails or save to database:

**Option 1: Save to a file**
```python
with open('submissions.txt', 'a') as f:
    f.write(f"{name}\n{email}\n{message}\n---\n")
```

**Option 2: Send email** (install Flask-Mail)
```bash
pip install Flask-Mail
```

**Option 3: Save to database** (install Flask-SQLAlchemy)
```bash
pip install Flask-SQLAlchemy
```

## Deployment

### Deploy to Heroku

1. Install Heroku CLI
2. Create `Procfile`:
   ```
   web: python app.py
   ```
3. Deploy:
   ```bash
   heroku login
   heroku create your-app-name
   git push heroku main
   ```

### Deploy to PythonAnywhere

1. Upload project to PythonAnywhere
2. Set up virtual environment
3. Configure web app to point to Flask app

### Deploy to AWS/Google Cloud

Follow platform-specific Flask deployment guides.

## Development Tips

- **Debug Mode**: Currently enabled. Disable for production: `app.run(debug=False)`
- **Static Files**: CSS and images go in `static/` folder
- **Templates**: All HTML templates use Jinja2 templating
- **Hot Reload**: Changes to templates reload automatically in debug mode

## Browser Support

- Chrome (latest)
- Firefox (latest)
- Safari (latest)
- Edge (latest)
- Mobile browsers (iOS Safari, Chrome Mobile)

## License

This project is open source and available for personal use.

## Support

For issues or questions:
1. Check the code comments
2. Review Flask documentation: https://flask.palletsprojects.com/
3. Check HTML/CSS validity

## Future Enhancements

Consider adding:
- Blog section
- Skills progress bars
- Testimonials carousel
- Newsletter subscription
- Dark mode toggle
- Multi-language support
- Analytics tracking
- Image optimization

---

**Built with Flask** 🚀
