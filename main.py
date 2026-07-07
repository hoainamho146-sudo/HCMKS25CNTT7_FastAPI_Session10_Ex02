# Phân tích lỗi

# STT: 1
# Phương thức truy vấn hiện tại:
# .one()

# Tình huống gây lỗi (Edge Case):
# - order_id không tồn tại trong database (ví dụ: 999).
# - .one() sẽ phát sinh ngoại lệ NoResultFound.
# - Nếu không xử lý ngoại lệ, API trả về lỗi 500 và có thể lộ Stack Trace.

# Phương thức thay thế an toàn hơn:
# - Dùng .first() để trả về None nếu không tìm thấy dữ liệu.
# - Kiểm tra nếu order is None thì raise HTTPException(
#       status_code=status.HTTP_404_NOT_FOUND,
#       detail="Order not found"
#   )

from fastapi import FastAPI, HTTPException, status
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import declarative_base, sessionmaker

DATABASE_URL = "mysql+pymysql://root:password@localhost:3306/ecommerce_db"

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base = declarative_base()


class OrderModel(Base):
    __tablename__ = "orders"

    id = Column(Integer, primary_key=True)
    customer_name = Column(String(100))
    total_price = Column(Integer)


app = FastAPI()


@app.get("/orders/{order_id}")
def get_order_detail(order_id: int):
    db = SessionLocal()

    try:
        order = db.query(OrderModel).filter(OrderModel.id == order_id).first()

        if order is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Order not found"
            )

        return {
            "id": order.id,
            "customer": order.customer_name
        }

    finally:
        db.close()
