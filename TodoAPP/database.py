from sqlalchemy import create_engine #2.Open connection and use db

from sqlalchemy.orm import sessionmaker #4.create session to interact with the database,now session,db in future

from sqlalchemy.ext.declarative import declarative_base #6.create base class for models

SQLALCHEMY_DATABASE_URL='sqlite:///./todos.db' # 1.create a db innside fastapi application

engine=create_engine(SQLALCHEMY_DATABASE_URL,connect_args={'check_same_thread':False}) #3.connect_args={'check_same_thread':False}==each thread handles different connections independently

SessionLocal=sessionmaker(autocommit=False,autoflush=False,bind=engine)#5.create session to interact with the database

Base=declarative_base() #7.create base class for models

"""
1.create db in fastapi application-->url
2.open connection and use db-->create engine library
3.connect_args={'check_same_thread':False}==each thread handles different connections independently -->create_enfgine(url,connect_args)
4.create session to interact with the database,now session,db in future-->import statement for .orm import sessionmaker
5.create session to interact with the database-->sessionlocal
6.create base class for models-->import .declarative import declarative_base
7.create base class for models-->Base=declarative_base() create instance
"""