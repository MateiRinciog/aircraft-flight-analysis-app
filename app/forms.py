from flask_wtf import FlaskForm
from wtforms import StringField, FloatField, SubmitField
from wtforms.validators import DataRequired, InputRequired, Length, NumberRange

class FlightAnalysisForm(FlaskForm):
    name = StringField("Analysis name", validators=[DataRequired(), Length(min=1, max=100)])
    submit = SubmitField("Create Analysis")

class MeasurementForm(FlaskForm):
    time_s = FloatField("Time [s]", validators=[InputRequired(), NumberRange(min=0)])
    altitude_m = FloatField("Altitude [m]", validators=[InputRequired()])
    velocity_m_s = FloatField("Velocity [m/s]", validators=[InputRequired(), NumberRange(min=0)])
    temperature_c = FloatField("Temperature [°C]", validators=[InputRequired(), NumberRange(min=-273.14)])
    pressure_hpa = FloatField("Pressure [hPa]", validators=[InputRequired(), NumberRange(min=0.01)])
    submit = SubmitField("Add Measurement")

class DeleteAnalysisForm(FlaskForm):
    submit = SubmitField("Delete")