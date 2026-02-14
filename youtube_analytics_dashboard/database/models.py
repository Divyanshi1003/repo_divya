from sqlalchemy import Column, String, Integer, Text, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from database.db_connection import Base


class Channel(Base):
    __tablename__ = "channels"

    channel_id = Column(String(100), primary_key=True)
    channel_name = Column(String(200))
    description = Column(Text)
    subscribers = Column(Integer)
    total_videos = Column(Integer)
    total_views = Column(Integer)
    created_date = Column(DateTime)
    thumbnail_url = Column(Text)

    videos = relationship("Video", back_populates="channel")


class Video(Base):
    __tablename__ = "videos"

    video_id = Column(String(100), primary_key=True)
    channel_id = Column(String(100), ForeignKey("channels.channel_id"))
    title = Column(Text)
    description = Column(Text)
    publish_date = Column(DateTime)
    duration = Column(Integer)
    thumbnail_url = Column(Text)

    channel = relationship("Channel", back_populates="videos")
    statistics = relationship("VideoStatistics", back_populates="video", uselist=False)


class VideoStatistics(Base):
    __tablename__ = "video_statistics"

    id = Column(Integer, primary_key=True, autoincrement=True)
    video_id = Column(String(100), ForeignKey("videos.video_id"), unique=True)
    views = Column(Integer)
    likes = Column(Integer)
    comments = Column(Integer)

    video = relationship("Video", back_populates="statistics")