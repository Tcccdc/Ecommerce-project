from flask import Blueprint, request, jsonify
from app.models import OrderInfo, OrderItem, Goods
from app.extensions import db
from datetime import datetime

order_bp = Blueprint("order", __name__, url_prefix="/api/order")

CURRENT_USER_ID = 1

@order_bp.route("/", methods=["POST"])
def create_order():
    data = request.json
    goods_id = data.get("goods_id")
    quantity = data.get("quantity", 1)

    goods = Goods.query.get_or_404(goods_id)

    if goods.stock < quantity:
        return {"msg": "库存不足，下单失败"}, 400

    total_amount = goods.price * quantity

    # 1️⃣ 创建订单主表
    order = OrderInfo(
        user_id=CURRENT_USER_ID,
        total_amount=total_amount,
        status="CREATED",
        created_at=datetime.now()
    )
    db.session.add(order)
    db.session.flush()  # 关键：获取 order.id

    # 2️⃣ 创建订单明细
    order_item = OrderItem(
        order_id=order.id,
        goods_id=goods.id,
        goods_name=goods.name,
        goods_price=goods.price,
        quantity=quantity,
        subtotal=total_amount
    )
    db.session.add(order_item)

    # 3️⃣ 扣库存
    goods.stock -= quantity

    db.session.commit()

    return {
        "msg": "下单成功",
        "order_id": order.id,
        "total_amount": float(total_amount)
    }