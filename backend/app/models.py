from sqlalchemy import Column, Integer, String, Text

from backend.app.database import Base

class Consultation(Base):

    __tablename__ = "consultations"

    id = Column(Integer, primary_key=True, index=True)

    patient_case = Column(Text)

    diagnostic_summary = Column(Text)

    interim_care = Column(Text)

    physician_treatment = Column(Text)

    final_report = Column(Text)