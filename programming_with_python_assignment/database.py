from sqlalchemy import create_engine, Column, Integer, Float, String
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import pandas as pd

Base = declarative_base()

# DYNAMICALLY CREATE IdealFunction WITH y1 to y50
IdealFunction = type(
    'IdealFunction',
    (Base,),
    {
        '__tablename__': 'ideal_functions',
        'id': Column(Integer, primary_key=True),
        'x': Column(Float),
        **{f'y{i}': Column(Float) for i in range(1, 51)}
    }
)

class TrainData(Base):
    __tablename__ = 'train_data'
    id = Column(Integer, primary_key=True)
    x = Column(Float)
    y1 = Column(Float)
    y2 = Column(Float)
    y3 = Column(Float)
    y4 = Column(Float)

class TestResult(Base):
    __tablename__ = 'test_results'
    id = Column(Integer, primary_key=True)
    x = Column(Float)
    y = Column(Float)
    delta_y = Column(Float)
    ideal_function_no = Column(String)

class DatabaseHandler:
    def __init__(self, db_name='ideal_functions.db'):
        self.engine = create_engine(f'sqlite:///{db_name}', echo=False)
        Base.metadata.create_all(self.engine)
        self.Session = sessionmaker(bind=self.engine)

    def insert_train_data(self, df: pd.DataFrame):
        session = self.Session()
        for _, row in df.iterrows():
            rec = TrainData(x=row['x'], y1=row['y1'], y2=row['y2'], y3=row['y3'], y4=row['y4'])
            session.add(rec)
        session.commit()
        session.close()

    def insert_ideal_data(self, df: pd.DataFrame):
        session = self.Session()
        for _, row in df.iterrows():
            data = {'x': row['x']}
            data.update({f'y{i}': row.get(f'y{i}', 0.0) for i in range(1, 51)})
            rec = IdealFunction(**data)
            session.add(rec)
        session.commit()
        session.close()

    def insert_test_result(self, result: dict):
        session = self.Session()
        rec = TestResult(
            x=result['x'],
            y=result['y'],
            delta_y=result['delta_y'],
            ideal_function_no=result['ideal_function_no']
        )
        session.add(rec)
        session.commit()
        session.close()