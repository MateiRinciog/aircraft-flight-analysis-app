from app import db
from app.models import FlightAnalysis, Measurement

def test_home_page(client):
    response = client.get("/")

    assert response.status_code == 200
    assert b"Flight Analyzer" in response.data

def test_new_analysis_page(client):
    response = client.get("/new-analysis")

    assert response.status_code == 200
    assert b"Create a new analysis" in response.data

def test_create_analysis(client, app):
    response = client.post(
        "/new-analysis",
        data={"name": "Test Flight"},
        follow_redirects=True
    )

    assert response.status_code == 200
    assert b"Test Flight" in response.data

    with app.app_context():
        flight = FlightAnalysis.query.filter_by(name="Test Flight").first()
        assert flight is not None

def test_add_measurement(client, app):
    with app.app_context():
        flight = FlightAnalysis(name="Measurement Test")
        db.session.add(flight)
        db.session.commit()
        flight_id = flight.id

    response = client.post(
        f"/analysis/{flight_id}/measurements",
        data={
            "time_s": 0,
            "altitude_m": 0,
            "velocity_m_s": 0,
            "temperature_c": 15,
            "pressure_hpa": 1013.25
        },
        follow_redirects=True
    )

    assert response.status_code == 200

    with app.app_context():
        measurement = Measurement.query.filter_by(flight_analysis_id=flight_id).first()
        assert measurement is not None
        assert measurement.altitude_m == 0

def test_invalid_measurement_time(client, app):
    with app.app_context():
        flight = FlightAnalysis(name="Time Test")
        db.session.add(flight)
        db.session.commit()

        first_measurement = Measurement(
            flight_analysis_id=flight.id,
            time_s=10,
            altitude_m=100,
            velocity_m_s=50,
            temperature_c=15,
            pressure_hpa=1000
        )

        db.session.add(first_measurement)
        db.session.commit()

        flight_id = flight.id

    response = client.post(
        f"/analysis/{flight_id}/measurements",
        data={
            "time_s": 5,
            "altitude_m": 200,
            "velocity_m_s": 60,
            "temperature_c": 14,
            "pressure_hpa": 990
        },
        follow_redirects=True
    )

    assert response.status_code == 200
    assert b"Time must be greater than the previous measurement time." in response.data

    with app.app_context():
        measurements = Measurement.query.filter_by(flight_analysis_id=flight_id).all()
        assert len(measurements) == 1

def test_results_page(client, app):
    with app.app_context():
        flight = FlightAnalysis(name="Results Test")
        db.session.add(flight)
        db.session.commit()

        measurement_1 = Measurement(
            flight_analysis_id=flight.id,
            time_s=0,
            altitude_m=0,
            velocity_m_s=0,
            temperature_c=15,
            pressure_hpa=1013.25
        )

        measurement_2 = Measurement(
            flight_analysis_id=flight.id,
            time_s=10,
            altitude_m=500,
            velocity_m_s=100,
            temperature_c=10,
            pressure_hpa=950
        )

        db.session.add_all([measurement_1, measurement_2])
        db.session.commit()

        flight_id = flight.id

    response = client.get(f"/analysis/{flight_id}/results")

    assert response.status_code == 200
    assert b"Analysis Results" in response.data
    assert b"Flight Charts" in response.data

def test_history_page(client, app):
    with app.app_context():
        flight = FlightAnalysis(name="History Test")
        db.session.add(flight)
        db.session.commit()

    response = client.get("/history")

    assert response.status_code == 200
    assert b"History Test" in response.data

def test_delete_analysis(client, app):
    with app.app_context():
        flight = FlightAnalysis(name="Delete Route Test")
        db.session.add(flight)
        db.session.commit()
        flight_id = flight.id

    response = client.post(
        f"/analysis/{flight_id}/delete",
        follow_redirects=True
    )

    assert response.status_code == 200

    with app.app_context():
        flight = db.session.get(FlightAnalysis, flight_id)
        assert flight is None