# 🗳️ School Election System

A web app for running Head Boy, Head Girl, and House Captain elections.

---

## 🚀 How to Run

### Step 1: Start the Django Backend
```bash
cd school_election/backend
pip install django djangorestframework django-cors-headers pillow
python manage.py runserver
```
Backend runs at: http://127.0.0.1:8000

### Step 2: Open the Frontend
Open `school_election/frontend/index.html` in any web browser.

---

## 🔑 Admin Login (Django Admin)
- URL: http://127.0.0.1:8000/admin/
- Username: `admin`
- Password: `admin123`

---

## 🏠 Pre-loaded Candidates

**Head Boy** (school-wide — everyone can vote):
1. Mehul Suthar
2. Mihirsingh
3. Kunj Mori
4. Himanshu

**Head Girl** (school-wide — everyone can vote):
1. Mahi Kanojiya
2. Drashti Mistri

**House Captain — AGNI** (only Agni students can vote):
1. Jinal Parmar
2. Rishva Gohil

**House Captain — VAYU** (only Vayu students can vote):
1. Samreet Kaur
2. Zoya Khan

**House Captain — JAL** (only Jal students can vote):
1. Aryan Sharma
2. Anjali Sindha

**House Captain — PRITHVI** (only Prithvi students can vote):
1. Nancy Gupta
2. Nandini Rathod

---

## 📖 How Voting Works (IMPORTANT RULE)

1. Student enters their **Roll Number**
2. Student selects their **House** (Agni / Vayu / Jal / Prithvi) from a dropdown
3. Student then sees:
   - **Head Boy** & **Head Girl** candidates — always visible, everyone can vote
   - **Only their own house's House Captain** candidates — other 3 houses are hidden
4. Even if someone tries to cheat by calling the API directly, the **backend rejects** any vote for a house that doesn't match the `voter_house` they sent — this is enforced server-side, not just hidden in the UI.
5. Each roll number can vote only **once per category** (Head Boy, Head Girl, House Captain).

---

## 👨‍🏫 Admin Panel Features
- Add/edit/delete candidates for any category
- Add new election categories (e.g. if you want "House Vice-Captain" too)
- Open/close voting with a single toggle
- Reset all votes
- See live results split by category & house

---

## 📡 API Endpoints
| Method | URL | Description |
|--------|-----|-------------|
| GET | /api/elections/ | Get all active elections + candidates |
| POST | /api/vote/ | Submit a vote (`candidate_id`, `voter_id`, `voter_house`) |
| GET | /api/results/ | View live results grouped by category |
| GET/PUT | /api/settings/ | Election settings |
| GET/POST | /api/admin-elections/ | Manage election categories |
| GET/POST | /api/admin-candidates/ | Manage candidates |
| PUT/DELETE | /api/admin-candidates/<id>/ | Edit/delete a candidate |
| POST | /api/reset-votes/ | Reset all votes |

**Vote request body example:**
```json
{
  "candidate_id": 7,
  "voter_id": "10A001",
  "voter_house": "agni"
}
```
If `voter_house` doesn't match the candidate's house election, the server returns a 403 error.

---

## 🌍 Deploying for Free (Backend on Render, Frontend on Netlify)

This lets students vote from any PC/phone just by opening a link — no one needs to run Python.

### Part A — Deploy the Backend on Render

1. Put the **`backend/`** folder in its own GitHub repository (create a free account at github.com if needed, then "New repository" → upload the `backend` folder contents to it).
2. Go to **render.com** → sign up free (GitHub login is easiest) → **New → Web Service**.
3. Connect your GitHub repo.
4. Render will detect Python. Set these fields:
   - **Build Command:** `./build.sh`
   - **Start Command:** `gunicorn election_project.wsgi`
5. Add a free **PostgreSQL** database (Render dashboard → New → PostgreSQL → free tier). Copy its **Internal Database URL**.
6. In your Web Service → **Environment** tab, add:
   - `DATABASE_URL` = (paste the Postgres Internal Database URL)
   - `SECRET_KEY` = any long random string
7. Click **Deploy**. Wait ~2–5 minutes.
8. You'll get a URL like: `https://school-election-xxxx.onrender.com`
9. Visit `https://school-election-xxxx.onrender.com/admin/` to confirm the admin login page loads.
10. **Re-create your superuser and seed data** (Render's free Postgres starts empty):
    - In Render dashboard → your Web Service → **Shell** tab, run:
      ```bash
      python manage.py createsuperuser
      ```
    - Then either re-add candidates via `/admin/`, or paste the seeding Python script (ask Claude if you need it again) into the Shell.

> ⚠️ Free Render web services "sleep" after 15 minutes of no traffic and take ~30–50 seconds to wake up on the next request. This is normal on the free tier — just let the first vote/page load take a little longer.

### Part B — Deploy the Frontend on Netlify

1. Open `frontend/index.html` and find this line near the top of the `<script>` section:
   ```js
   const API = 'http://127.0.0.1:8000/api';
   ```
   Change it to your Render URL:
   ```js
   const API = 'https://school-election-xxxx.onrender.com/api';
   ```
2. Go to **netlify.com** → sign up free.
3. Drag and drop your whole `frontend/` folder onto the Netlify dashboard ("Deploy manually" / drag-and-drop area).
4. Netlify gives you a live link like: `https://school-election.netlify.app`

### Done! 🎉
- **Students** open: `https://school-election.netlify.app` → vote from any device
- **You** open the same link → log in to Results / Admin Panel as before
- Login passwords for Results/Admin are still inside `index.html` — change them before sharing the link publicly if you want different credentials.

