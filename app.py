import os
from flask import Flask, render_template, request, redirect, url_for, jsonify
from extensions import db
from forms import CafeForm

def create_app(db_path=None):
    app = Flask(__name__)
    app.config['SECRET_KEY'] = os.environ.get('FLASK_SECRET', 'dev-secret-change-me')
    # Default DB path: project root cafes.db. If db_path passed, use it.
    if db_path:
        app.config['SQLALCHEMY_DATABASE_URI'] = f"sqlite:///{db_path}"
    else:
        # Use local file cafes.db (project root) by default
        app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///cafes.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    db.init_app(app)

    # Import models inside factory after db.init_app to avoid circular import
    with app.app_context():
        from models import Cafe
        db.create_all()

    # Routes
    @app.route('/')
    def index():
        from models import Cafe
        cafes = Cafe.query.all()
        return render_template('index.html', cafes=cafes)

    # REST API: GET list
    @app.route('/api/cafes', methods=['GET'])
    def api_get_cafes():
        from models import Cafe
        cafes = Cafe.query.all()
        return jsonify([c.to_dict() for c in cafes])

    # REST API: POST add
    @app.route('/api/cafes', methods=['POST'])
    def api_add_cafe():
        from models import Cafe
        data = request.get_json() or {}
        required = ['name', 'location', 'has_wifi', 'has_coffee']
        if not all(k in data for k in required):
            return jsonify({'error': 'missing fields'}), 400
        cafe = Cafe(
            name=data['name'],
            location=data['location'],
            seats=data.get('seats'),
            has_wifi=bool(data['has_wifi']),
            has_coffee=bool(data['has_coffee']),
            img_url=data.get('img_url')
        )
        db.session.add(cafe)
        db.session.commit()
        return jsonify(cafe.to_dict()), 201

    # REST API: DELETE
    @app.route('/api/cafes/<int:cafe_id>', methods=['DELETE'])
    def api_delete_cafe(cafe_id):
        from models import Cafe
        cafe = Cafe.query.get(cafe_id)
        if not cafe:
            return jsonify({'error': 'not found'}), 404
        db.session.delete(cafe)
        db.session.commit()
        return jsonify({'success': True}), 200

    # Web form to add cafe
    @app.route('/add', methods=['GET', 'POST'])
    def add_cafe():
        from models import Cafe
        form = CafeForm()
        if form.validate_on_submit():
            cafe = Cafe(
                name=form.name.data,
                location=form.location.data,
                seats=form.seats.data,
                has_wifi=form.has_wifi.data,
                has_coffee=form.has_coffee.data,
                img_url=form.img_url.data
            )
            db.session.add(cafe)
            db.session.commit()
            return redirect(url_for('index'))
        return render_template('add_cafe.html', form=form)

    # Delete via web (POST)
    @app.route('/delete/<int:cafe_id>', methods=['POST'])
    def delete_cafe(cafe_id):
        from models import Cafe
        cafe = Cafe.query.get_or_404(cafe_id)
        db.session.delete(cafe)
        db.session.commit()
        return redirect(url_for('index'))

    return app

if __name__ == '__main__':
    # If you want to use a different path for DB (e.g. /mnt/data/cafes.db), pass it:
    # app = create_app('/mnt/data/cafes.db')
    app = create_app()
    app.run(debug=True)
