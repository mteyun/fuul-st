from sqlalchemy import Column, Integer, ForeignKey

from database import Base


class Pin_Profile(Base):
    __tablename__ = 'pin_profile'
    id = Column(Integer, primary_key=True)
    pin_id =  Column(Integer(), ForeignKey("pins.id"))
    profile_id =  Column(Integer(), ForeignKey("bprofiles.id"))

    # author - pin
    # book - profile