from flask import Blueprint, jsonify, request
from flask_login import current_user, login_required

from app.models.trek import Trek
from app.utils.decorators import role_required
from app.services.trek_service import staff_treks, update_trek

staff_bp = Blueprint('staff', __name__)


@staff_bp.route('/treks', methods=['GET'])
@login_required
@role_required('staff')
def get_assigned_treks():
    treks = staff_treks(current_user.id)
    return jsonify([trek.to_dict(include_participant_count=True) for trek in treks])


@staff_bp.route('/treks/<int:trek_id>', methods=['PATCH'])
@login_required
@role_required('staff')
def update_assigned_trek(trek_id):
    trek = Trek.query.get_or_404(trek_id)
    if trek.assigned_staff_id != current_user.id:
        return jsonify({'error': 'Unauthorized access to this trek'}), 403

    payload = request.get_json() or {}
    update_trek(trek, payload, staff_update=True)
    return jsonify(trek.to_dict())


@staff_bp.route('/treks/<int:trek_id>/participants', methods=['GET'])
@login_required
@role_required('staff')
def get_trek_participants(trek_id):
    trek = Trek.query.get_or_404(trek_id)
    if trek.assigned_staff_id != current_user.id:
        return jsonify({'error': 'Unauthorized access to participants'}), 403

    participants = [booking.user.to_dict() for booking in trek.bookings]
    return jsonify(participants)
