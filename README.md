
# EventSphere – Event Management & Booking Platform

EventSphere is a Django-based web application that allows users to discover events, book tickets, manage event registrations, and share feedback. It provides separate functionality for attendees and event organizers.

## Features

### Attendee
- User registration and login
- Browse and search upcoming events
- Filter events by category
- View event details
- Book event tickets
- View booking history
- Cancel bookings
- Submit ratings and reviews for eligible completed events

### Organizer
- Organizer registration and login
- Create, edit, and delete events
- Manage created events
- View attendee bookings
- Confirm or reject pending bookings
- View event booking analytics

### Additional Features
- Role-based access control
- Event capacity validation
- Unique booking references
- Booking and payment status tracking
- Responsive user interface
- Django admin integration

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Django | Web framework |
| SQLite | Database |
| HTML5 | Page structure |
| CSS3 | Styling |
| Bootstrap 5 | Responsive UI |
| JavaScript | Frontend interactions |
| Git & GitHub | Version control |

## Project Structure

```text
EventSphere/
│
├── accounts/
│   ├── migrations/
│   ├── templates/accounts/
│   ├── models.py
│   ├── views.py
│   ├── forms.py
│   └── urls.py
│
├── events/
│   ├── migrations/
│   ├── static/events/
│   ├── templates/events/
│   ├── models.py
│   ├── views.py
│   ├── forms.py
│   └── urls.py
│
├── bookings/
│   ├── migrations/
│   ├── templates/bookings/
│   ├── models.py
│   ├── views.py
│   └── urls.py
│
├── config/
│   └── settings.py
│
├── manage.py
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/monika2174/EventSphere.git
cd EventSphere
```

### 2. Create a virtual environment

```bash
python -m venv env
```

### 3. Activate the virtual environment

Windows PowerShell:

```powershell
.\env\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file in the project root:

```env
DJANGO_SECRET_KEY=your_generated_secret_key
```

Generate a secret key using:

```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

### 6. Apply database migrations

```bash
python manage.py migrate
```

### 7. Create an admin account (optional)

```bash
python manage.py createsuperuser
```

### 8. Run the development server

```bash
python manage.py runserver
```

Open the application:

http://127.0.0.1:8000/

## Database

EventSphere currently uses SQLite for storing:
- User accounts
- Event categories
- Event details
- Ticket bookings
- Reviews and ratings

## Payment Information

The application tracks payment statuses, but a live payment gateway has not yet been integrated.

## Future Enhancements

- Payment gateway integration
- Email notifications
- Event reminders
- QR-code-based ticket verification
- Advanced event analytics

## Author

**Monika Borra**

- GitHub: https://github.com/monika2174
- LinkedIn: https://www.linkedin.com/in/monikaborra/

---

If you find this project useful, feel free to explore the repository!
