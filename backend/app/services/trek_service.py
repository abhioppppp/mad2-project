from datetime import datetime
from app.extensions import db
from app.models.trek import Trek
from app.models.user import User
from app.utils.cache import delete_cached_keys


def parse_date(date_str):
    """Parse date string in ISO format (YYYY-MM-DD)"""
    if not date_str:
        return None
    if isinstance(date_str, str):
        return datetime.strptime(date_str, '%Y-%m-%d').date()
    return date_str


def list_treks(search=None):
    query = Trek.query
    if search:
        query = query.filter(
            (Trek.name.ilike(f'%{search}%')) |
            (Trek.location.ilike(f'%{search}%'))
        )
    return query.order_by(Trek.start_date.asc()).all()


def create_trek(payload):
    trek = Trek(
        name=payload.get('name', 'New Trek'),
        location=payload.get('location', 'Unknown'),
        difficulty=payload.get('difficulty', 'Easy'),
        duration_days=int(payload.get('duration_days', 1)),
        available_slots=int(payload.get('available_slots', 0)),
        status=payload.get('status', 'Pending'),
        start_date=parse_date(payload.get('start_date')),
        end_date=parse_date(payload.get('end_date')),
        description=payload.get('description'),
    )
    db.session.add(trek)
    db.session.commit()
    delete_cached_keys('treks*')
    return trek


def update_trek(trek, payload, staff_update=False):
    if payload.get('name'):
        trek.name = payload['name']
    if payload.get('location'):
        trek.location = payload['location']
    if payload.get('difficulty'):
        trek.difficulty = payload['difficulty']
    if payload.get('duration_days') is not None:
        trek.duration_days = int(payload['duration_days'])
    if payload.get('available_slots') is not None:
        trek.available_slots = int(payload['available_slots'])
    if payload.get('status'):
        trek.status = payload['status']
    if payload.get('start_date'):
        trek.start_date = parse_date(payload['start_date'])
    if payload.get('end_date'):
        trek.end_date = parse_date(payload['end_date'])
    if payload.get('description'):
        trek.description = payload['description']

    if staff_update and payload.get('completion_status'):
        trek.status = payload['completion_status']

    db.session.commit()
    delete_cached_keys('treks*')
    return trek


def assign_trek_staff(trek, staff_id):
    staff = User.query.filter_by(id=staff_id, role='staff').first()
    if not staff:
        raise ValueError('Invalid staff member')
    trek.assigned_staff_id = staff.id
    db.session.commit()
    delete_cached_keys('treks*')
    return trek


def delete_trek(trek):
    """Delete a trek from the database"""
    db.session.delete(trek)
    db.session.commit()
    delete_cached_keys('treks*')
    return True


def staff_treks(staff_id):
    return Trek.query.filter_by(assigned_staff_id=staff_id).order_by(Trek.start_date.asc()).all()


def search_treks(search=None, difficulty=None, location=None, duration=None):
    query = Trek.query.filter(Trek.status == 'Open')
    if search:
        query = query.filter(
            (Trek.name.ilike(f'%{search}%')) |
            (Trek.location.ilike(f'%{search}%'))
        )
    if difficulty:
        query = query.filter_by(difficulty=difficulty)
    if location:
        query = query.filter(Trek.location.ilike(f'%{location}%'))
    if duration:
        query = query.filter_by(duration_days=int(duration))
    return query.order_by(Trek.start_date.asc()).all()
