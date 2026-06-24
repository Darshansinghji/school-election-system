#!/bin/bash
echo "🗳️  Starting School Election System..."
echo ""
echo "Starting Django backend..."
cd "$(dirname "$0")/backend"
pip install django djangorestframework django-cors-headers pillow --break-system-packages -q
python manage.py runserver &
sleep 2
echo ""
echo "✅ Backend running at http://127.0.0.1:8000"
echo "✅ Open frontend/index.html in your browser"
echo ""
echo "Admin: http://127.0.0.1:8000/admin/ | user: admin | pass: admin123"
