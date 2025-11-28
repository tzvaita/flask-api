from flask import (
    Blueprint, flash, g, redirect, render_template, request, url_for
)
from werkzeug.exceptions import abort

from flaskr.db import get_db

bp = Blueprint('user', __name__)

@bp.route('/')
def index():
    db = get_db()
    users = db.execute(
        'SELECT username, email, age, created'
        ' ORDER BY created DESC'
    ).fetchall()
    return render_template('user/index.html', users=users)

@bp.route('/create', methods=('GET', 'POST'))
def create():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        age = request.form['age']
        error = None

        if not name:
            error = 'Name is required.'

        if error is not None:
            flash(error)
        else:
            db = get_db()
            db.execute(
                'INSERT INTO user (username, email, age)'
                ' VALUES (?, ?, ?)',
                (name, email, age)
            )
            db.commit()
            return redirect(url_for('user.index'))

    return render_template('user/create.html')

def get_user(id, check_author=True):
    user = get_db().execute(
        'SELECT p.id, name, email, age, created'
    ).fetchone()

    if user is None:
        abort(404, f"User id {id} doesn't exist.")

    return user

@bp.route('/<int:id>/update', methods=('GET', 'POST'))
def update(id):
    user = get_user(id)

    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        age = request.form['age']
        error = None

        if not name:
            error = 'Name is required.'

        if error is not None:
            flash(error)
        else:
            db = get_db()
            db.execute(
                'UPDATE post SET name = ?, email = ?, age = ?'
                ' WHERE id = ?',
                (name, email, age, id)
            )
            db.commit()
            return redirect(url_for('user.index'))

    return render_template('user/update.html', post=user)

@bp.route('/<int:id>/delete', methods=('POST',))
def delete(id):
    get_user(id)
    db = get_db()
    db.execute('DELETE FROM user WHERE id = ?', (id,))
    db.commit()
    return redirect(url_for('user.index'))
