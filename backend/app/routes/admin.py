from flask import Blueprint, jsonify, request
from flask_login import login_required
from app.models.booking import Booking
from app.models.trek import Trek
from app.models.user import User
from app.services.auth_service import create_staff
from app.services.trek_service import create_trek, list_treks, update_trek, assign_trek_staff, delete_trek
from app.services.booking_service import list_all_bookings
from app.utils.cache import get_cached_treks, make_cache_key, set_cached_treks
from app.utils.decorators import role_required

admin_bp = Blueprint('admin', __name__)


@admin_bp.route('/dashboard', methods=['GET'])
@login_required
@role_required('admin')
def dashboard():
    total_treks = Trek.query.count()
    total_users = User.query.filter_by(role='user').count()
    total_staff = User.query.filter_by(role='staff').count()
    total_bookings = Booking.query.count()

    return jsonify({
        'total_treks': total_treks,
        'total_users': total_users,
        'total_staff': total_staff,
        'total_bookings': total_bookings,
    })


@admin_bp.route('/treks', methods=['GET'])
@login_required
@role_required('admin')
def get_treks():
    search = request.args.get('search')
    cache_key = make_cache_key('admin_treks', search=search)
    cached = get_cached_treks(cache_key)
    if cached is not None:
        return jsonify(cached)

    treks = list_treks(search)
    treks_data = [trek.to_dict() for trek in treks]
    set_cached_treks(cache_key, treks_data)
    return jsonify(treks_data)


@admin_bp.route('/treks', methods=['POST'])
@login_required
@role_required('admin')
def create_new_trek():
    payload = request.get_json() or {}
    trek = create_trek(payload)
    return jsonify(trek.to_dict()), 201


@admin_bp.route('/treks/<int:trek_id>', methods=['PUT', 'PATCH'])
@login_required
@role_required('admin')
def edit_trek(trek_id):
    payload = request.get_json() or {}
    trek = Trek.query.get_or_404(trek_id)
    update_trek(trek, payload)
    return jsonify(trek.to_dict())


@admin_bp.route('/treks/<int:trek_id>', methods=['DELETE'])
@login_required
@role_required('admin')
def remove_trek(trek_id):
    trek = Trek.query.get_or_404(trek_id)
    delete_trek(trek)
    return jsonify({'message': 'Trek deleted successfully'}), 200


@admin_bp.route('/treks/<int:trek_id>/assign', methods=['PATCH'])
@login_required
@role_required('admin')
def assign_staff_to_trek(trek_id):
    payload = request.get_json() or {}
    staff_id = payload.get('staff_id')
    trek = Trek.query.get_or_404(trek_id)
    try:
        assign_trek_staff(trek, staff_id)
    except ValueError as exc:
        return jsonify({'error': str(exc)}), 400
    return jsonify(trek.to_dict())


@admin_bp.route('/staff', methods=['GET'])
@login_required
@role_required('admin')
def get_staff():
    search = request.args.get('search')
    query = User.query.filter_by(role='staff')
    if search:
        query = query.filter(
            (User.name.ilike(f'%{search}%')) |
            (User.email.ilike(f'%{search}%'))
        )
    staff = query.all()
    return jsonify([member.to_dict() for member in staff])


@admin_bp.route('/staff', methods=['POST'])
@login_required
@role_required('admin')
def add_staff():
    payload = request.get_json() or {}
    staff = create_staff(payload)
    if not staff:
        return jsonify({'error': 'Unable to create staff account.'}), 400
    return jsonify(staff.to_dict()), 201


@admin_bp.route('/users', methods=['GET'])
@login_required
@role_required('admin')
def get_users():
    search = request.args.get('search')
    query = User.query.filter_by(role='user')
    if search:
        query = query.filter(
            (User.name.ilike(f'%{search}%')) |
            (User.email.ilike(f'%{search}%'))
        )
    users = query.all()
    return jsonify([user.to_dict() for user in users])


@admin_bp.route('/users/<int:user_id>/status', methods=['PATCH'])
@login_required
@role_required('admin')
def update_user_status(user_id):
    payload = request.get_json() or {}
    status = payload.get('status')
    user = User.query.get_or_404(user_id)
    if user.role != 'user':
        return jsonify({'error': 'Invalid user account.'}), 400
    if status:
        user.status = status
        from app.extensions import db
        db.session.commit()
    return jsonify(user.to_dict())


@admin_bp.route('/staff/<int:staff_id>/status', methods=['PATCH'])
@login_required
@role_required('admin')
def update_staff_status(staff_id):
    payload = request.get_json() or {}
    status = payload.get('status')
    staff = User.query.get_or_404(staff_id)
    if staff.role != 'staff':
        return jsonify({'error': 'Invalid staff account.'}), 400
    if status:
        staff.status = status
        from app.extensions import db
        db.session.commit()
    return jsonify(staff.to_dict())


@admin_bp.route('/bookings', methods=['GET'])
@login_required
@role_required('admin')
def get_bookings():
    bookings = list_all_bookings()
    return jsonify([booking.to_dict() for booking in bookings])
