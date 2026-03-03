from flask import Flask
from app.config  import Config
from .extensions import db
from flask_cors import CORS

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    CORS(app, origins=["http://localhost:5173"]) #后端开启跨域选项
    from .routes.goods import goods_bp
    from .routes.cart import cart_bp
    from .routes.order import order_bp

    app.register_blueprint(goods_bp)
    app.register_blueprint(cart_bp)
    app.register_blueprint(order_bp)

    return app

