# Quick Start Guide - Flask Portfolio Website

## 🚀 Get Started in 3 Steps

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Run the Application
```bash
python app.py
```

### Step 3: Open in Browser
Navigate to: **http://localhost:5000**

---

## 📋 What You Get

✅ **Full Portfolio Website** with:
- Home page with hero section
- Skills showcase (Backend, Frontend, Tools, Soft Skills)
- Featured projects gallery
- Professional portfolio page with project details
- About page with your journey
- Working contact form with validation
- Responsive design for all devices
- Error pages (404, 500)

---

## 🎨 Customization Quick Tips

### 1. Update Your Information
Edit `templates/index.html`:
- Line 10: Change your title and subtitle
- Line 25-50: Update your skills
- Line 60-90: Add/modify featured projects

### 2. Change Colors
Edit `static/css/style.css`:
- Line 8-10: Update primary, secondary, accent colors

### 3. Update Social Links
Edit `templates/contact.html`:
- Line 45-60: Add your email, location, social profiles

### 4. Add Your Projects
Edit `app.py` in the `portfolio()` function:
```python
projects = [
    {
        'title': 'Your Project Name',
        'description': 'What you built',
        'technologies': 'Tech1, Tech2, Tech3',
        'link': 'https://your-link.com'
    },
]
```

---

## 🧪 Test the App

Run the test suite to verify everything works:
```bash
python test.py
```

Expected output:
```
✓ Home Page            /              Status: 200
✓ Portfolio Page       /portfolio     Status: 200
✓ About Page           /about         Status: 200
✓ Contact Page         /contact       Status: 200
✓ 404 Page             /nonexistent   Status: 404
✓ Form Submission      Status: 200
```

---

## 📁 Project Files

```
portfolio_website/
├── app.py                 ← Flask routes and logic
├── requirements.txt       ← Python dependencies
├── test.py               ← Test suite
├── README.md             ← Full documentation
├── QUICKSTART.md         ← This file
├── templates/            ← HTML pages
│   ├── base.html         ← Base template (nav, footer)
│   ├── index.html        ← Home page
│   ├── portfolio.html    ← Projects page
│   ├── about.html        ← About page
│   ├── contact.html      ← Contact form
│   ├── 404.html          ← 404 error page
│   └── 500.html          ← 500 error page
└── static/css/
    └── style.css         ← All styling (responsive)
```

---

## 🌐 Routes Available

| URL | Page |
|-----|------|
| http://localhost:5000/ | Home |
| http://localhost:5000/portfolio | Projects |
| http://localhost:5000/about | About |
| http://localhost:5000/contact | Contact Form |

---

## ⚙️ Configuration

### Debug Mode
Currently enabled for development. To disable:
- Edit `app.py`, line 47
- Change `debug=True` to `debug=False`

### Port
To use a different port, edit line 47 in `app.py`:
```python
app.run(debug=True, host='0.0.0.0', port=8000)  # Use port 8000
```

---

## 📞 Contact Form

The contact form currently:
- ✓ Validates all fields on client-side
- ✓ Submits without page reload (AJAX)
- ✓ Shows success/error messages
- ✓ Prints submissions to console

To send emails, install Flask-Mail:
```bash
pip install Flask-Mail
```

---

## 🚢 Deployment

### Heroku
```bash
heroku login
heroku create your-portfolio
git push heroku main
```

### PythonAnywhere
1. Upload files
2. Create virtual environment
3. Configure web app

### Local Network
Access from other devices:
```bash
python app.py  # Will be available at http://YOUR_IP:5000
```

---

## ❓ Troubleshooting

**"Flask not found" error**
```bash
pip install -r requirements.txt
```

**"Address already in use"**
- Flask is already running on port 5000
- Kill the process or use different port

**Templates not found**
- Make sure `templates/` folder exists in same directory as `app.py`

**CSS not loading**
- Make sure `static/css/style.css` exists
- Check browser console for 404 errors

---

## 📚 Learn More

- Flask: https://flask.palletsprojects.com/
- Jinja2: https://jinja.palletsprojects.com/
- CSS Grid: https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_Grid_Layout
- Responsive Design: https://developer.mozilla.org/en-US/docs/Learn/CSS/CSS_layout/Responsive_Design

---

## 🎯 Next Steps

1. ✅ Run `python app.py`
2. ✅ Open http://localhost:5000
3. ✅ Test all pages and forms
4. ✅ Customize with your information
5. ✅ Deploy to production

---

**Happy coding! 🎉**
