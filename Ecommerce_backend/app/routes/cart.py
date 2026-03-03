from flask import Blueprint, request, jsonify
from app.models import Cart, Goods
from app.extensions import db
from datetime import datetime

cart_bp = Blueprint("cart", __name__,url_prefix="/api/cart")

CURRENT_USER_ID = 1

# 查看购物车
@cart_bp.route("/", methods=["GET"])
def cart_list():
    carts = Cart.query.filter_by(user_id=CURRENT_USER_ID).all()
    result = []

    for c in carts:
        goods = Goods.query.get(c.goods_id)
        if not goods:
            continue

        result.append({
            "cart_id": c.id,
            "goods_id": goods.id,
            "name": goods.name,
            "price": float(goods.price),
            "quantity": c.quantity,
            "image_url": goods.image_url,
            "subtotal": float(goods.price * c.quantity)
        })

    return jsonify(result)

# 加入购物车
@cart_bp.route("/", methods=["POST"])
def add_to_cart():
    data = request.json
    goods_id = data.get("goods_id")
    quantity = data.get("quantity", 1)

    goods = Goods.query.get_or_404(goods_id)

    if goods.stock < quantity:
        return {"msg": "库存不足，无法加入购物车"}, 400

    cart = Cart(
        user_id=CURRENT_USER_ID,
        goods_id=goods_id,
        quantity=quantity,
        created_at=datetime.now()
    )

    db.session.add(cart)
    db.session.commit()

    return {"msg": "加入购物车成功"}

# 删除购物车商品
@cart_bp.route("/<int:cart_id>", methods=["DELETE"])
def delete_cart(cart_id):
    cart = Cart.query.get_or_404(cart_id)
    db.session.delete(cart)
    db.session.commit()

    return {"msg": "删除成功"}