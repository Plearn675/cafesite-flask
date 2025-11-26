from extensions import db

# Change __tablename__ if your DB table has a different name.
class Cafe(db.Model):
    __tablename__ = 'cafes'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String, nullable=False)
    location = db.Column(db.String, nullable=False)
    seats = db.Column(db.String)
    has_wifi = db.Column(db.Boolean, default=False)
    has_coffee = db.Column(db.Boolean, default=False)
    img_url = db.Column(db.String)

    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'location': self.location,
            'seats': self.seats,
            'has_wifi': self.has_wifi,
            'has_coffee': self.has_coffee,
            'img_url': self.img_url
        }
