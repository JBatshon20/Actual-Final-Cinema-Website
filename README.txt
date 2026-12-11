WEB APPLICATION PROJECT - CINEMA WEBSITE

AUTHORS
James Batshon - NIA 100612178
Roman Boyer- NIA 100613221

INDIVIDUAL CONTRIBUTIONS
Difficult to summarise the exact individual contributions as both authors contributed a little to almost every part of the project. Can be very lossely summed up with: 
100612178: Development of backend functionality, database integration, booking and ticket management and front-facing interface/CSS stylesheet and HTML design. 
100613221: Development of frontend functionality, customer-facing features and javascript features.

ADDITIONAL FUNCTIONALITY

-Instant movie title search and genre filtering using client-side JavaScript.
-Customer cancellation of upcoming bookings with automatic seat release and removal of associated food orders.
-Interactive JavaScript quantity controls, live itemised booking totals and package savings.
-Printable booking receipts with preservation of historical prices and package details.
-Management dashboard displaying movie, customer, screening and reservation statistics.
-Screen creation with configurable names and seating capacities.
-Prevention of overlapping screenings when manager picks a date and time (15-minute turnover period).
-Showtime sorting by screening date or movie title.
-Management removal of showtimes without existing reservations.
-Staff management of weekday ticket prices.
-Existing movie editing with live JavaScript preview, reset and cancel functionality.
-Movie removal from the public website while preserving existing bookings.
-Configurable package components, food quantities and ticket quantities, with independent purchasing of packages and individual tickets for custemor.
-Automatic discount validation and deactivation of invalid packages.
-Prevention of concurrent overbooking using atomic SQL updates and database transactions.
-Poster Implementation: 
   - Poster validation: Client-side JavaScript checks file extensions, MIME types and file sizes. Server-side validation uses Pillow to verify image integrity and dimensions.
   - Poster resising and optimisation: Pillow resizes images to fit within 900 × 1350 pixels, preserves their aspect ratio and converts them to WebP format with unique UUID filenames.

-Password protection: Werkzeug's generate_password_hash() and check_password_hash() functions are used to securely hash and verify passwords without storing plaintext passwords. Registration requires password confirmation and a length of 10–128 characters.
-CSRF protection: Flask-WTF generates and validates signed CSRF tokens included in hidden form fields, rejecting POST requests containing missing or invalid tokens.

-Role-based access control: Custom Python decorators restrict customer and management functionality according to account roles. Server-side ownership checks prevent customers from viewing or cancelling other customers' bookings.
-Additional security measures: HTTPOnly and SameSite session cookies, Content Security Policy and HTTP security headers.
-Various testing functions implemented using pytest

-Responsive and customer friendly cinema-themed interface that I spent A LOT of time on.


Running Website
Use Python 3.11+ on UC3M lab computer.
Create a local .env file in the project root with:
SECRET_KEY=<long-random-secret>
SQLALCHEMY_DATABASE_URI=mysql+pymysql://27_webapp_03:<N3PER9Nt>@mysql.lab.it.uc3m.es/27_webapp_03a
Above is the database credentials we were using.

python -m pip install -r requirements.txt
python main.py init
python app.py

Open http://127.0.0.1:5000/.
Create a manager account with:
python main.py create-admin --admin-email manager@example.com
Choose a password of at least 10 characters when prompted.

Staff can add weekday prices, screens, movies, future showtimes and food/packages before booking tests. 
Customers register through the website.

Testing with pytest (33 tests):
python -m pip install pytest
python -m pytest -q

Generative artificial intelligence (ChatGPT, including GPT-6.1 Sol) was used during the development of this project for the following purposes:

Assisting with the visual design of CSS stylesheets and HTML templates, including layout, website branding and descriptive flavour text adding realism and life to the website.
Brainstorming ideas for additional functionality.
Providing debugging suggestions and guidance in resolving technical issues that authors could not figure out.
Generating placeholder images 
Used significantly for designing tests using pytest.
