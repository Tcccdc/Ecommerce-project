from datetime import datetime
from .extensions import db
# 连接数据库表模块 数据库模型与表的映射

class User(db.Model):
    __tablename__ = "user"

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50))
    password = db.Column(db.String(100))
    created_at = db.Column(db.DateTime)


class Goods(db.Model):
    __tablename__ = "goods"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    price = db.Column(db.Numeric(10, 2))
    stock = db.Column(db.Integer)
    image_url = db.Column(db.String(255))
    category = db.Column(db.String(50))
    created_at = db.Column(db.DateTime)


class Cart(db.Model):
    __tablename__ = "cart"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer)
    goods_id = db.Column(db.Integer)
    quantity = db.Column(db.Integer)
    created_at = db.Column(db.DateTime)


class OrderInfo(db.Model):
    __tablename__ = "order_info"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer)
    total_amount = db.Column(db.Numeric(10, 2))
    status = db.Column(db.String(20))
    created_at = db.Column(db.DateTime)


class OrderItem(db.Model):
    __tablename__ = "order_item"

    id = db.Column(db.Integer, primary_key=True)
    order_id = db.Column(db.Integer)
    goods_id = db.Column(db.Integer)
    goods_name = db.Column(db.String(100))
    goods_price = db.Column(db.Numeric(10, 2))
    quantity = db.Column(db.Integer)
    subtotal = db.Column(db.Numeric(10, 2))