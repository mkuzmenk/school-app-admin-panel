from database.db import *


class Discipline(Base):
    __tablename__ = 'disciplines'

    discipline_id = Column(mysql.INTEGER, primary_key=True, autoincrement=True)
    discipline_name = Column(mysql.VARCHAR(255), nullable=False)

    time_table_discipline = relationship('TimeTable', back_populates='discipline_time_table',
                                         foreign_keys='TimeTable.time_table_discipline_ref')


    def __init__(self, discipline_id, discipline_name):
        self.discipline_id = discipline_id
        self.discipline_name = discipline_name

    def __str__(self):
        return f'{self.discipline_id} - {self.discipline_name}'


from .time_table import TimeTable # noqa: E402
