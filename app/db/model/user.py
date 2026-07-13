from app.db.main_file_db import Model
from sqlalchemy.orm import Mapped,mapped_column
from sqlalchemy import Integer



class User(Model):
    __tablename__='user'


    id:Mapped[int]=mapped_column(primary_key=True)
    name:Mapped[str]=mapped_column(unique=True,nullable=False)
    age:Mapped[int]=mapped_column(nullable=False)
    bio:Mapped[str]=mapped_column(nullable=True)
    password:Mapped[str]=mapped_column(nullable=False)



    '''def set_password(self, password: str):
        """Устанавливает хэш пароля"""
        self.password_hash = pwd_context.hash(password)
    
    def verify_password(self, password: str) -> bool:
        """Проверяет пароль"""
        return pwd_context.verify(password, self.password_hash'''