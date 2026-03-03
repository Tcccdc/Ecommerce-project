from .auth import auth_bp
from app.routes.goods import goods_bp


def register_routes(app):
    app.register_blueprint(auth_bp)
    app.register_blueprint(goods_bp)