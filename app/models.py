from .extensions import db
from datetime import date

class User(db.Model):

    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)

    username = db.Column(
        db.String(50), 
        nullable = False,
        unique = True
    )

    password_hash = db.Column(
        db.String(255),
        nullable = False
    )


class Category(db.Model):

    __tablename__ = "categories"

    id = db.Column(db.Integer, primary_key=True)

    name = db.Column(db.String(80), nullable=False)

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False
    )

    color = db.Column(db.String(7), nullable=False, default="#888888")


class Expense(db.Model):

    __tablename__ = "expenses"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False
    )

    category_id = db.Column(
        db.Integer,
        db.ForeignKey("categories.id"),
        nullable=False
    )

    amount = db.Column(
        db.Numeric(10,2),
        nullable=False
    )

    spent_on = db.Column(
        db.Date,
        nullable=False,
        default=date.today
    )

    note = db.Column(
        db.String(200),
        nullable=True
    )