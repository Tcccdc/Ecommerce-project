class Config:
    SQLALCHEMY_DATABASE_URI = (
        "mysql+pymysql://root:123456@127.0.0.1:3306/ecommerce_db?charset=utf8mb4"
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    JWT_SECRET_KEY = "mini-ecommerce_db-secret-key"