from src.lending_system.models.transactions import Transaction
from src.lending_system.db.session import LocalSession


if __name__ == '__main__':
    db = LocalSession()
    trans = db.query(Transaction).filter(Transaction.id == 36).first()
    db.delete(trans)
    db.commit()