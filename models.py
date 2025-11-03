import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, Column, String, Integer, Boolean, Float, ForeignKey
from sqlalchemy.orm import declarative_base, relationship

load_dotenv()

# cria a conexão com o banco de dados
db_string = os.getenv('DATABASE_URL')
db = create_engine(db_string)

# cria a base do banco
Base = declarative_base()

# cria as classes/tabelas do banco
class User(Base):
    __tablename__ = 'users' # opcional

    id = Column('id', Integer, primary_key=True, autoincrement=True)
    name = Column('name', String)
    email = Column('email', String, nullable=False)
    password = Column('password', String)
    active = Column('active', Boolean)
    admin = Column('admin', Boolean, default=False)

    def __init__(self, name, email, password, active=True, admin=False):
        self.name = name
        self.email = email
        self.password = password
        self.active = active
        self.admin = admin


class Order(Base):
    __tablename__ = 'orders'

    id = Column('id', Integer, primary_key=True, autoincrement=True)
    user = Column('user', ForeignKey('users.id'))
    status = Column('status', String)
    price = Column('preco', Float)
    itens = relationship('OrderItem', cascade='all, delete')

    def __init__(self, user, status='PENDING', price=0):
        self.user = user
        self.status = status
        self.price = price

    def calcular_preco(self):
        self.price = sum(item.unit_price * item.amount for item in self.itens)

class OrderItem(Base):
    __tablename__ = 'order_itens'

    id = Column('id', Integer, primary_key=True, autoincrement=True)
    amount = Column('amount', Integer)
    flavor = Column('flavor', String)
    size = Column('size', String)
    unit_price = Column('unit_price', Float)
    order = Column('order', ForeignKey('orders.id'))

    def __init__(self, amount, flavor, size, unit_price, order):
        self.amount = amount
        self.flavor = flavor
        self.size = size
        self.unit_price = unit_price
        self.order = order
