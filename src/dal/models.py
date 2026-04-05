from sqlalchemy import Column, Integer, String, Float, DateTime, ARRAY, Text
from sqlalchemy.sql import func
from src.dal.database_client import Base

class User(Base):
    __tablename__ = "users"

    userid    = Column(Integer, primary_key=True, autoincrement=True)
    accountid = Column(Integer, nullable=False)
    email     = Column(String(255), unique=True, nullable=False)
    usertype  = Column(String(50))
    country   = Column(String(100))
    city      = Column(String(100))
    jobtitle  = Column(String(150))
    status    = Column(String(50), default="active")
    createdat = Column(DateTime, server_default=func.now())

class Account(Base):
    __tablename__ = "accounts"

    accountid   = Column(Integer, primary_key=True, autoincrement=True)
    accountname = Column(String(255), nullable=False)
    createdate   = Column(DateTime, server_default=func.now())

class Clouddrive(Base):
    __tablename__ = "clouddrive"

    contentid        = Column(Integer, primary_key=True, autoincrement=True)
    accountid        = Column(Integer, nullable=False)
    sourcecontentid  = Column(String(255))
    contenturl       = Column(Text)
    contentname      = Column(String(500))
    contenttype      = Column(String(100))
    ownersname       = Column(String(255))
    lastmodifieddate = Column(DateTime)
    thumbnailurl     = Column(Text)
    provider         = Column(String(100))
    sharedwith       = Column(ARRAY(String))
    createdate       = Column(DateTime, server_default=func.now())

class Webpage(Base):
    __tablename__ = "webpages"

    contentid                 = Column(Integer, primary_key=True, autoincrement=True)
    accountid                 = Column(Integer, nullable=False)
    contenturl                = Column(Text)
    contentname               = Column(String(500))
    contenttype               = Column(String(100))
    thumbnailurl              = Column(Text)
    provider                  = Column(String(100))
    lastembeddinggeneratedate = Column(DateTime)
    createdate                = Column(DateTime, server_default=func.now())

class Embedding(Base):
    __tablename__ = "embeddings"

    embeddingid                  = Column(Integer, primary_key=True, autoincrement=True)
    accountid                    = Column(Integer, nullable=False)
    source                       = Column(String(50), nullable=False)
    contentid                    = Column(Integer, nullable=False)
    chunknumber                  = Column(Integer, nullable=False)
    chunk                        = Column(Text, nullable=False)
    contentnameandchunkforsearch = Column(Text)
    createdate                   = Column(DateTime, server_default=func.now())

class Query(Base):
    __tablename__ = "queries"

    queryid             = Column(Integer, primary_key=True, autoincrement=True)
    userid              = Column(Integer, nullable=False)
    accountid           = Column(Integer, nullable=False)
    querytext           = Column(Text, nullable=False)
    fulltextsearchquery = Column(Text)
    createdate          = Column(DateTime, server_default=func.now())

class QueryResult(Base):
    __tablename__ = "queryresults"

    queryresultid            = Column(Integer, primary_key=True, autoincrement=True)
    queryid                  = Column(Integer, nullable=False)
    resultindex              = Column(Integer, nullable=False)
    confidencescore          = Column(Float)
    source                   = Column(String(50))
    contentid                = Column(Integer)
    chunkwisequeryresultsids = Column(ARRAY(Integer))
    action                   = Column(String(20))
    createdate               = Column(DateTime, server_default=func.now())

class ChunkWiseQueryResult(Base):
    __tablename__ = "chunkwisequeryresults"

    chunkwisequeryresultsid = Column(Integer, primary_key=True, autoincrement=True)
    queryid                 = Column(Integer, nullable=False)
    accountid               = Column(Integer, nullable=False)
    source                  = Column(String(50))
    contentid               = Column(Integer)
    chunknumber             = Column(Integer)
    keywordscore            = Column(Float, default=0)
    vectorscore             = Column(Float, default=0)
    hybridscore             = Column(Float, default=0)
    rerankerscore           = Column(Float, default=0)
    createdate              = Column(DateTime, server_default=func.now())

class SearchAnalytics(Base):
    __tablename__ = "searchanalytics"

    analyticsid   = Column(Integer, primary_key=True, autoincrement=True)
    queryid       = Column(Integer, nullable=False)
    userid        = Column(Integer, nullable=False)
    accountid     = Column(Integer, nullable=False)
    executiontime = Column(Float)
    resultcount   = Column(Integer)
    createdate    = Column(DateTime, server_default=func.now())