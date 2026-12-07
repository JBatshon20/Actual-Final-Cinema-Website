WEB APPLICATION PROJECT - CINEMA WEBSITE

AUTHORS
James Batshon - NIA 100612178
Roman Boyer- NIA 100613221

INDIVIDUAL CONTRIBUTIONS
100612178: 
100613221: ROMAN MAKE UP SOME INDIVIDUAL CONTRIBUTIONS AND PUT IT HERE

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
- Poster validation, resising and placeholder images.
- Password hashing, CSRF protection, private booking access and server-side validation.

Running Website
Use Python 3.11+ on UC3M lab computer.
Create a local .env file in the project root with:
SECRET_KEY=<long-random-secret>
SQLALCHEMY_DATABASE_URI=mysql+pymysql://27_webapp_03:<N3PER9Nt>@mysql.lab.it.uc3m.es/27_webapp_03a
Use database credentials given (above is the credentials we were using).

python -m pip install -r requirements.txt
python main.py init
python app.py

Open http://127.0.0.1:5000/.
Use an existing manager account, or create one with:
python main.py create-admin --admin-email manager@example.com
Choose a password of at least 10 characters when prompted.

If the database is empty, staff can add weekday prices, screens, movies, future showtimes and food/packages before booking tests. Customers register through the website.

Testing with pytest (33 tests):
python -m pip install pytest
python -m pytest -q

Generative artificial intelligence (ChatGPT, including GPT-6.1 Sol) was used during the development of this project for the following purposes:

Assisting with the visual design of CSS stylesheets and HTML templates, including layout, website branding and descriptive text.
Brainstorming ideas for additional functionality.
Providing debugging suggestions and guidance in resolving technical issues.
Generating placeholder images 
Used significantly for designing tests using pytest.
