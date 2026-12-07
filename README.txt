SCREENLANE CINEMA - WEB APPLICATION PROJECT

AUTHORS
James Batshon (confirm full name) - NIA 100612178
[Teammate full name] - NIA 100613221

INDIVIDUAL CONTRIBUTIONS
James Batshon: UC3M MariaDB configuration, database initialisation and removal of sample-data seeding. [Confirm remaining contributions.]
NIA 100613221: [Complete actual individual contributions.]

ADDITIONAL FUNCTIONALITY
- Instant movie title search and genre filtering.
- Customer cancellation of upcoming bookings, including food orders and automatic seat release.
- Interactive quantity controls and live itemised booking totals and package savings.
- Remaining-seat display, sold-out handling and concurrent overbooking prevention.
- Printable receipts and preservation of historical prices and food details.
- Management dashboard with movie, customer, screening and reservation statistics.
- Screen creation with configurable capacity.
- Screening overlap detection and 15-minute turnover period.
- Staff management of weekday ticket prices.
- Existing movie editing (title, genre, age rating and poster), with live preview, reset and cancel.
- Configurable package components and quantities, discount validation and automatic deactivation of invalid packages.
- Poster validation, resizing and placeholder images.
- Responsive cinema-themed interface and mobile navigation.
- Password hashing, CSRF protection, private booking access and server-side validation.

TESTING
Use Python 3.11+ on an authorised UC3M lab computer or virtual machine.
Create a local .env file in the project root with:
SECRET_KEY=<long-random-secret>
SQLALCHEMY_DATABASE_URI=mysql+pymysql://27_webapp_03:<your-db-password>@mysql.lab.it.uc3m.es/27_webapp_03a
Use the assigned database credentials; URL-encode special password characters.

python -m pip install -r requirements.txt
python main.py init
python app.py

Open http://127.0.0.1:5000/.
Use an existing manager account (credentials supplied privately), or create one with:
python main.py create-admin --admin-email manager@example.com
Choose a password of at least 10 characters when prompted.

No sample data is seeded. If the database is empty, staff must add weekday prices, screens, movies, future showtimes and food/packages before booking tests. Customers register through the website.
To test cancellation: book a future screening, open My Bookings, select the reservation, click Cancel booking and confirm. Check that the booking disappears and seats become available again. Past bookings cannot be cancelled.

Optional isolated automated tests:
python -m pip install pytest
python -m pytest -q
