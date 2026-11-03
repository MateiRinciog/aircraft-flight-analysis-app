from app import db
from app.models import FlightAnalysis, Measurement

def test_create_flight_analysis(app):
    with app.app_context():
        flight = FlightAnalysis(name="Test Flight")

        db.session.add(flight)
        db.session.commit()

        saved_flight = db.session.get(FlightAnalysis, flight.id)

        assert saved_flight is not None
        assert saved_flight.name == "Test Flight"

def test_create_measurement(app):
    with app.app_context():
        flight = FlightAnalysis(name="Test Flight")

        db.session.add(flight)
        db.session.commit()

        measurement = Measurement(
            flight_analysis_id=flight.id,
            time_s=0,
            altitude_m=0,
            velocity_m_s=0,
            temperature_c=15,
            pressure_hpa=1013.25
        )

        db.session.add(measurement)
        db.session.commit()

        saved_measurement = db.session.get(Measurement, measurement.id)

        assert saved_measurement is not None
        assert saved_measurement.flight_analysis_id == flight.id
        assert saved_measurement.time_s == 0

def test_flight_measurement_relationship(app):
    with app.app_context():
        flight = FlightAnalysis(name="Relationship Test")

        measurement = Measurement(
            time_s=0,
            altitude_m=0,
            velocity_m_s=0,
            temperature_c=15,
            pressure_hpa=1013.25
        )

        flight.measurements.append(measurement)

        db.session.add(flight)
        db.session.commit()

        assert len(flight.measurements) == 1
        assert flight.measurements[0].flight_analysis_id == flight.id
        assert measurement.flight_analysis.name == "Relationship Test"

def test_delete_flight_cascades_measurements(app):
    with app.app_context():
        flight = FlightAnalysis(name="Delete Test")

        measurement = Measurement(
            time_s=0,
            altitude_m=0,
            velocity_m_s=0,
            temperature_c=15,
            pressure_hpa=1013.25
        )

        flight.measurements.append(measurement)

        db.session.add(flight)
        db.session.commit()

        measurement_id = measurement.id

        db.session.delete(flight)
        db.session.commit()

        deleted_measurement = db.session.get(Measurement, measurement_id)

        assert deleted_measurement is None