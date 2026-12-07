# Bus-Booking


Bus booking and boarding system built with Django. A passenger books a seat on a route and date, gets a QR ticket, and the operator scans that ticket at boarding.

## How it works


The passenger fills in name, phone, travel date, bus route and seat number.
The app validates the booking: no past dates, seat number between 1 and 30, and the same seat cannot be booked twice on the same route and date.
The confirmation page shows a QR code that encodes the passenger's UUID.
The operator opens the scan page, scans the QR with the camera, and gets an answer: valid for today, expired, future date, inactive, or unknown ticket.
The dashboard shows total bookings, today's passengers and active tickets.


## Stack

Python, Django, Django REST Framework, SQLite, qrcode + Pillow for the QR tickets, server-rendered templates.

## Run it locally

python -m venv venv
source venv/bin/activate        (on Windows: venv\Scripts\activate)
pip install django djangorestframework qrcode pillow
python manage.py migrate
python manage.py runserver

Open http://127.0.0.1:8000/ for the dashboard, /register/ to book a seat, and /scan/ to check a ticket in.
