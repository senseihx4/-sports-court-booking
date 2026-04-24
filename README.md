# 🏸 Sports Court Booking System

A full-stack court reservation web app built with **Django**. Users can browse available sports courts, view open time slots, and book sessions — simulating real-world sports facility management platforms like BookMyShow Sports or Playo.

--- 

## ✨ Features

- 🏟️ Browse available sports courts
- 📅 Time slot selection & booking
- 👤 User authentication (signup / login / logout)
- 🚫 Double-booking prevention
- 📋 View your booking history
- 🛠️ Django Admin panel for court & slot management

---

## 🛠 Tech Stack

| Layer | Technology |
|---|---|
| Language | Python 3.x |
| Backend | Django |
| Frontend | HTML, CSS, JavaScript |
| Database | Django ORM (SQLite) |
| Auth | Django Authentication System |

---

## 📁 Project Structure

```
sports-court-booking/
├── manage.py
├── bookings/           # Booking logic, models, views
├── courts/             # Court listings & availability
├── accounts/           # User auth
├── templates/          # HTML templates
├── static/             # CSS, JS
└── db.sqlite3
```

---

## 🚀 Getting Started

### Prerequisites
- Python 3.8+
- pip

### Installation

```bash
# Clone the repo
git clone https://github.com/senseihx4/-sports-court-booking.git
cd -sports-court-booking

# Create & activate virtual environment
python -m venv venv
source venv/bin/activate       # Mac/Linux
venv\Scripts\activate          # Windows

# Install dependencies
pip install django

# Apply migrations
python manage.py migrate

# Create admin user
python manage.py createsuperuser

# Run the server
python manage.py runserver
```

Visit `http://127.0.0.1:8000` — use the admin panel at `/admin` to add courts and time slots.

---

## 🔄 Booking Flow

```
Browse Courts → Select Court → Choose Time Slot
      → Confirm Booking → View in My Bookings
```

---

## 🔮 Planned Improvements

- [ ] Online payment integration (Razorpay)
- [ ] Email booking confirmation
- [ ] Cancellation & refund flow
- [ ] Mobile responsive design
- [ ] REST API for mobile app
- [ ] Deploy to Railway / Render

---

## 👨‍💻 Author

**Kartik Sharma** — [GitHub](https://github.com/senseihx4) · [LinkedIn](https://www.linkedin.com/in/kartik-sharma-023a85322/)
