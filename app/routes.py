from flask import Blueprint, render_template, redirect, url_for, flash, request
from . import db
from .models import Task
from .forms import TaskForm
from datetime import datetime

bp = Blueprint('main', __name__)

@bp.route('/')
def index():
    tasks = Task.query.order_by(Task.created_at.desc()).all()
    return render_template('index.html', tasks=tasks)

@bp.route('/task/new', methods=['GET','POST'])
def create_task():
    form = TaskForm()
    if form.validate_on_submit():
        due = None
        if form.due_date.data:
            try:
                due = datetime.fromisoformat(form.due_date.data)
            except ValueError:
                flash('Format de date invalide. Utilisez YYYY-MM-DD ou YYYY-MM-DDTHH:MM')
                return render_template('form.html', form=form)
        task = Task(title=form.title.data, description=form.description.data, due_date=due, completed=form.completed.data)
        db.session.add(task)
        db.session.commit()
        flash('Tâche créée.')
        return redirect(url_for('main.index'))
    return render_template('form.html', form=form)

@bp.route('/task/<int:id>/edit', methods=['GET','POST'])
def edit_task(id):
    task = Task.query.get_or_404(id)
    form = TaskForm(obj=task)
    if form.validate_on_submit():
        task.title = form.title.data
        task.description = form.description.data
        if form.due_date.data:
            try:
                task.due_date = datetime.fromisoformat(form.due_date.data)
            except ValueError:
                flash('Format de date invalide.')
                return render_template('form.html', form=form, task=task)
        else:
            task.due_date = None
        task.completed = form.completed.data
        db.session.commit()
        flash('Tâche mise à jour.')
        return redirect(url_for('main.index'))
    return render_template('form.html', form=form, task=task)

@bp.route('/task/<int:id>/delete', methods=['POST'])
def delete_task(id):
    task = Task.query.get_or_404(id)
    db.session.delete(task)
    db.session.commit()
    flash('Tâche supprimée.')
    return redirect(url_for('main.index'))

@bp.route('/task/<int:id>/toggle', methods=['POST'])
def toggle_task(id):
    task = Task.query.get_or_404(id)
    task.completed = not task.completed
    db.session.commit()
    return redirect(url_for('main.index'))
