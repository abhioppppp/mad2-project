from flask import Blueprint, jsonify, request
from flask_login import current_user, login_required
from app.tasks.export_tasks import export_booking_history
from app.services.booking_service import create_booking, list_user_bookings
from app.services.trek_service import search_treks
from app.utils.cache import get_cached_treks, make_cache_key, set_cached_treks
from app.utils.decorators import role_required
from app.extensions import db

user_bp = Blueprint('user', __name__)


@user_bp.route('/treks', methods=['GET'])
@login_required
@role_required('user')
def available_treks():
    query = request.args.get('search')
    difficulty = request.args.get('difficulty')
    location = request.args.get('location')
    duration = request.args.get('duration')

    cache_key = make_cache_key(
        'treks',
        search=query,
        difficulty=difficulty,
        location=location,
        duration=duration,
    )
    cached = get_cached_treks(cache_key)
    if cached is not None:
        return jsonify(cached)

    treks = search_treks(query, difficulty, location, duration)
    treks_data = [trek.to_dict() for trek in treks]
    set_cached_treks(cache_key, treks_data)
    return jsonify(treks_data)


@user_bp.route('/bookings', methods=['GET'])
@login_required
@role_required('user')
def bookings():
    bookings = list_user_bookings(current_user.id)
    return jsonify([booking.to_dict() for booking in bookings])


@user_bp.route('/bookings', methods=['POST'])
@login_required
@role_required('user')
def book_trek():
    payload = request.get_json() or {}
    trek_id = payload.get('trek_id')
    booking, error = create_booking(current_user, trek_id)
    if error:
        return jsonify({'error': error}), 400
    return jsonify(booking.to_dict()), 201


@user_bp.route('/profile', methods=['PATCH'])
@login_required
@role_required('user')
def update_profile():
    payload = request.get_json() or {}
    if payload.get('name'):
        current_user.name = payload['name']
    if payload.get('phone'):
        current_user.phone = payload['phone']
    from app.extensions import db
    db.session.commit()
    return jsonify(current_user.to_dict())


@user_bp.route('/export', methods=['POST'])
@login_required
@role_required('user')
def export_history():
    export_booking_history.delay(current_user.id)

    return jsonify({
        "message": "Export started successfully. Your booking history will be emailed shortly."
    }), 202