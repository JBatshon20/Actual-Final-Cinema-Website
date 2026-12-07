from pathlib import Path
import subprocess

root = Path.cwd()
if not (root / 'routes/bookings.py').exists():
    raise SystemExit('Run this script from the cinema repository root.')

def edit(path, old, new):
    s = (root / path).read_text(encoding='utf-8')
    if old not in s:
        raise SystemExit(f'Expected source not found in {path}; no files changed.')
    return s.replace(old, new, 1)

route = edit('routes/bookings.py', 'from services.booking import BookingError, create_booking', 'from services.booking import BookingError, create_booking, cancel_booking')
route = route.replace('from flask import Blueprint, flash,', 'from flask import Blueprint, abort, flash,', 1)
route = route.replace('return render_template("bookings/detail.html", booking=booking)', 'return render_template("bookings/detail.html", booking=booking, can_cancel=booking.showtime.date_time > datetime.now())', 1)
route += '''\n\n@bp.post("/<int:booking_id>/cancel")
@customer_required
def cancel(booking_id):
    try:
        if not cancel_booking(current_user.id, booking_id):
            abort(404)
    except BookingError as error:
        flash(str(error), "error")
        return redirect(url_for("bookings.detail", booking_id=booking_id))
    flash("Your booking has been cancelled and the seats released.", "success")
    return redirect(url_for("bookings.index"))
'''
service = edit('services/booking.py', 'from sqlalchemy import select, update', 'from sqlalchemy import delete, select, update')
service += '''\n\ndef cancel_booking(user_id, booking_id):
    """Cancel an owned future reservation and restore seats atomically."""
    try:
        booking = db.session.scalar(
            select(Booking).where(Booking.id == booking_id, Booking.user_id == user_id)
            .with_for_update()
        )
        if booking is None:
            db.session.rollback()
            return False
        showtime_id, seat_count = booking.showtime_id, booking.number_of_seats
        db.session.execute(delete(BookingFoodItem).where(BookingFoodItem.booking_id == booking_id))
        removed = db.session.execute(delete(Booking).where(Booking.id == booking_id, Booking.user_id == user_id))
        if removed.rowcount != 1:
            db.session.rollback()
            return False
        restored = db.session.execute(
            update(Showtime).where(Showtime.id == showtime_id, Showtime.date_time > datetime.now())
            .values(remaining_seats=Showtime.remaining_seats + seat_count)
        )
        if restored.rowcount != 1:
            raise BookingError("Bookings cannot be cancelled after the screening has started.")
        db.session.commit()
        return True
    except Exception:
        db.session.rollback()
        raise
'''
button = '<button class="btn btn-primary" type="button" data-print>Print reservation</button>'
detail = edit('templates/bookings/detail.html', button, button + '''
{% if can_cancel %}
<form method="post" action="{{ url_for('bookings.cancel', booking_id=booking.id) }}" data-confirm="Cancel this booking, including all tickets and food? This cannot be undone.">
    <input type="hidden" name="csrf_token" value="{{ csrf_token() }}">
    <button class="btn btn-secondary" type="submit">Cancel booking</button>
</form>
{% endif %}''')
index = edit('templates/bookings/index.html', 'View booking ↗', 'View or cancel booking ↗')
tests = '''from datetime import datetime, timedelta
from sqlalchemy import select
from models import Booking, BookingFoodItem, FoodBeverage, Showtime, User, db
from services.booking import create_booking


def test_cancel_releases_seats(customer_login, app):
    with app.app_context():
        combo_id = db.session.scalar(select(FoodBeverage.id).where(FoodBeverage.is_package.is_(True)))
    response = customer_login.post('/bookings/new/1', data={'number_of_seats': '3', f'product_{combo_id}': '2'}, follow_redirects=True)
    assert b'Cancel booking' in response.data
    with app.app_context():
        booking_id = db.session.scalar(select(Booking.id))
        assert db.session.get(Showtime, 1).remaining_seats == 2
    assert customer_login.get(f'/bookings/{booking_id}/cancel').status_code == 405
    response = customer_login.post(f'/bookings/{booking_id}/cancel', follow_redirects=True)
    assert b'Your booking has been cancelled' in response.data
    assert customer_login.post(f'/bookings/{booking_id}/cancel').status_code == 404
    with app.app_context():
        assert db.session.get(Showtime, 1).remaining_seats == 5
        assert db.session.scalar(select(Booking.id)) is None
        assert db.session.scalar(select(BookingFoodItem.id)) is None


def test_cannot_cancel_other_booking(client, app):
    with app.app_context():
        booking_id = create_booking(db.session.get(User, 1), 1, 2, {}).id
    client.post('/account/register', data={'email': 'other@example.com', 'password': 'other-password-123', 'confirm_password': 'other-password-123'})
    client.post('/account/login', data={'email': 'other@example.com', 'password': 'other-password-123'})
    assert client.post(f'/bookings/{booking_id}/cancel').status_code == 404
    with app.app_context():
        assert db.session.get(Booking, booking_id) is not None
        assert db.session.get(Showtime, 1).remaining_seats == 3


def test_cannot_cancel_past_booking(customer_login, app):
    with app.app_context():
        booking_id = create_booking(db.session.get(User, 1), 1, 2, {}).id
        db.session.get(Showtime, 1).date_time = datetime.now() - timedelta(hours=1)
        db.session.commit()
    assert b'Cancel booking' not in customer_login.get(f'/bookings/{booking_id}').data
    response = customer_login.post(f'/bookings/{booking_id}/cancel', follow_redirects=True)
    assert b'Bookings cannot be cancelled after the screening has started.' in response.data
    with app.app_context():
        assert db.session.get(Booking, booking_id) is not None
        assert db.session.get(Showtime, 1).remaining_seats == 3


def test_staff_cannot_cancel(staff_login):
    assert staff_login.post('/bookings/1/cancel').status_code == 403
'''
readme = Path(__file__).with_name('README.TXT').read_text(encoding='utf-8')
if (root/'README.TXT').exists() or (root/'tests/test_cancellation.py').exists():
    raise SystemExit('README.TXT or cancellation tests already exist; refusing to overwrite.')
for path, content in {'routes/bookings.py':route, 'services/booking.py':service, 'templates/bookings/detail.html':detail, 'templates/bookings/index.html':index, 'tests/test_cancellation.py':tests, 'README.TXT':readme}.items():
    (root/path).write_text(content, encoding='utf-8')
for path in subprocess.check_output(['git','ls-files','-z']).decode().split('\0'):
    if path.lower().endswith('.md'):
        (root/path).unlink(missing_ok=True)
print('Changes applied locally. Review README.TXT, run pytest, then commit and push.')
