from flask import Blueprint, render_template, redirect, url_for, flash

from app import db
from app.forms import FlightAnalysisForm, MeasurementForm, DeleteAnalysisForm
from app.models import FlightAnalysis, Measurement
from app.services.validation import validate_time
from app.services.analysis import prepare_analysis_results
from app.services.charts import generate_analysis_charts

main = Blueprint("main", __name__)

@main.route("/")
def home():
    return render_template("home.html")

@main.route("/new-analysis", methods=["GET", "POST"])
def new_analysis():
    form = FlightAnalysisForm()

    if form.validate_on_submit():
        flight = FlightAnalysis(name=form.name.data)

        db.session.add(flight)
        db.session.commit()

        return redirect(url_for("main.measurements", analysis_id=flight.id))

    return render_template("new_analysis.html", form=form)

@main.route("/analysis/<int:analysis_id>/measurements", methods=["GET", "POST"])
def measurements(analysis_id):
    flight = db.get_or_404(FlightAnalysis, analysis_id)
    form = MeasurementForm()

    if form.validate_on_submit():
        last_measurement = Measurement.query.filter_by(
            flight_analysis_id=analysis_id
        ).order_by(Measurement.time_s.desc()).first()

        if last_measurement and not validate_time(last_measurement.time_s, form.time_s.data):
            flash("Time must be greater than the previous measurement time.", "danger")

        else:
            measurement = Measurement(
                flight_analysis_id=flight.id,
                time_s=form.time_s.data,
                altitude_m=form.altitude_m.data,
                velocity_m_s=form.velocity_m_s.data,
                temperature_c=form.temperature_c.data,
                pressure_hpa=form.pressure_hpa.data
            )

            db.session.add(measurement)
            db.session.commit()

            return redirect(url_for("main.measurements", analysis_id=flight.id))

    measurements = Measurement.query.filter_by(
        flight_analysis_id=analysis_id
    ).order_by(Measurement.time_s.asc()).all()

    return render_template("measurements.html", flight=flight, form=form, measurements=measurements)

@main.route("/analysis/<int:analysis_id>/results")
def results(analysis_id):
    flight = db.get_or_404(FlightAnalysis, analysis_id)

    measurements = Measurement.query.filter_by(
        flight_analysis_id=analysis_id
    ).order_by(Measurement.time_s.asc()).all()

    if not measurements:
        flash("Add at least one measurement before viewing the results.", "warning")
        return redirect(url_for("main.measurements", analysis_id=flight.id))

    analysis_results, statistics = prepare_analysis_results(measurements)
    charts = generate_analysis_charts(analysis_results)

    return render_template(
        "results.html",
        flight=flight,
        results=analysis_results,
        statistics=statistics,
        charts=charts
    )

@main.route("/history")
def history():
    flights = FlightAnalysis.query.order_by(FlightAnalysis.created_at.desc()).all()
    delete_form = DeleteAnalysisForm()

    return render_template("history.html", flights=flights, delete_form=delete_form)

@main.route("/analysis/<int:analysis_id>/delete", methods=["POST"])
def delete_analysis(analysis_id):
    flight = db.get_or_404(FlightAnalysis, analysis_id)
    form = DeleteAnalysisForm()

    if form.validate_on_submit():
        db.session.delete(flight)
        db.session.commit()

    return redirect(url_for("main.history"))