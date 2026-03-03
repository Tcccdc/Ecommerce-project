from flask import Blueprint, jsonify, request
from app.models import Goods

goods_bp = Blueprint("goods", __name__, url_prefix="/api/goods")


@goods_bp.route("/", methods=["GET"])
def list_goods():
    category = request.args.get("category")

    query = Goods.query  #Goods是models.py中定义的数据库模型类 构建ORM模型查询对象
    if category:
        query = query.filter_by(category=category)

    goods_list = query.all() #执行查询

    return jsonify([ #返回格式化数据
        {
            "id": g.id,
            "name": g.name,
            "price": float(g.price),
            "stock": g.stock,
            "image_url": g.image_url,
            "category": g.category
        }
        for g in goods_list
    ])


@goods_bp.route("/<int:goods_id>", methods=["GET"])
def goods_detail(goods_id):
    g = Goods.query.get_or_404(goods_id)

    return jsonify({
        "id": g.id,
        "name": g.name,
        "price": float(g.price),
        "stock": g.stock,
        "image_url": g.image_url,
        "category": g.category
    })