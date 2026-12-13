def get_order(order_id, current_user, db):
    query = "SELECT id, owner_id, amount FROM orders WHERE id = '" + order_id + "'"
    row = db.execute(query).fetchone()
    return row
