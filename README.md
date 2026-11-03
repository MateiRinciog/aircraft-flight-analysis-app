# Flight Analyzer

Flight Analyzer is a Flask web application for processing aircraft flight measurements and transforming them into clear engineering information.

The application allows the user to create a flight analysis, enter sequential flight measurements, automatically calculate relevant atmospheric and flight parameters, identify flight phases, visualize the evolution of the main parameters and store previous analyses in a local database.

The project combines aerospace engineering calculations with Python web development, database management, input validation, automated testing and graphical visualization.

> **Current availability:** Flight Analyzer currently runs locally using the Flask development server. It is accessible through `localhost` / `127.0.0.1` on the computer running the application and is **not currently deployed or publicly accessible on the Internet**.

---

## Application Preview

### Home

![Flight Analyzer Home](docs/images/home.png)

### Flight Measurements

![Flight Measurements](docs/images/measurements.png)

### Analysis Results

![Analysis Results](docs/images/results_summary.png)

### Flight Charts

![Flight Charts](docs/images/charts.png)

### Analysis History

![Analysis History](docs/images/history.png)

---

## Project Evolution

Flight Analyzer is an extended and redesigned version of an earlier Python project called **Aircraft Flight Data Analyzer**.

The original project focused mainly on processing aircraft flight measurements using standalone Python modules. It calculated parameters such as:

- air density;
- speed of sound;
- Mach number;
- dynamic pressure;
- rate of climb;
- flight phase.

The current project keeps the original aerospace engineering concept but significantly expands it into a complete web application.

The main improvements include:

- transformation from a script-based Python project into a Flask web application;
- graphical user interface for entering flight measurements;
- creation of multiple independent flight analyses;
- persistent local storage using SQLite and SQLAlchemy;
- validated user input;
- automatic summary statistics;
- graphical visualization of flight parameters;
- analysis history;
- reopening previously created analyses;
- deletion of analyses and their associated measurements;
- separation of calculations, validation, analysis, database and web-routing logic;
- automated testing using pytest.

The flight-phase classification was also improved.

The original project classified the aircraft mainly using phases such as:

```text
GROUND
CLIMB
CRUISE
DESCENT
```

The current application introduces an additional:

```text
PARKED
```

state.

This allows the application to distinguish between an aircraft that is moving on or near the ground and an aircraft that is essentially stationary.

The simplified classification logic therefore supports:

```text
PARKED
GROUND
CLIMB
CRUISE
DESCENT
```

This project represents an evolution of the original engineering analysis rather than an unrelated replacement of it.

---

## Main Features

- Create multiple flight analyses.
- Enter aircraft measurements manually.
- Store measurements in chronological order.
- Validate user input before processing.
- Save analyses and measurements in a SQLite database.
- Automatically calculate atmospheric and flight parameters.
- Determine the aircraft flight phase.
- Calculate summary statistics for each analysis.
- Generate graphical representations of flight parameters.
- Reopen previous analyses from the History page.
- Delete analyses and their associated measurements.
- Automatically test calculations, validation, database models and Flask routes.

---

## Input Data

Each measurement contains five values:

- Time `[s]`
- Altitude `[m]`
- Velocity `[m/s]`
- Temperature `[°C]`
- Pressure `[hPa]`

Measurements are entered sequentially.

The application requires the time of every new measurement to be greater than the time of the previous measurement.

Temperature and pressure are entered using practical units and are converted internally before the engineering calculations are performed.

---

## Flight Calculations

The engineering calculations are separated from the Flask interface and implemented in the service layer of the application.

### Unit Conversion

Pressure is converted from hectopascals to pascals:

$$
p_{Pa}=100p_{hPa}
$$

Temperature is converted from degrees Celsius to Kelvin:

$$
T_K=T_C+273.15
$$

### Air Density

Air density is calculated using the ideal-gas relation:

$$
\rho=\frac{p}{RT}
$$

where:

- $\rho$ — air density `[kg/m³]`
- $p$ — static pressure `[Pa]`
- $R$ — specific gas constant for air
- $T$ — absolute temperature `[K]`

The application uses:

$$
R=287.05\;J/(kg\cdot K)
$$

### Speed of Sound

The local speed of sound is calculated using:

$$
a=\sqrt{\gamma RT}
$$

with:

$$
\gamma=1.4
$$

for air.

### Mach Number

Mach number is calculated from aircraft velocity and local speed of sound:

$$
M=\frac{V}{a}
$$

### Dynamic Pressure

Dynamic pressure is calculated using:

$$
q=\frac{1}{2}\rho V^2
$$

### Rate of Climb

For two consecutive measurements:

$$
ROC=\frac{h_2-h_1}{t_2-t_1}
$$

A positive value indicates climbing, while a negative value indicates descending.

The first measurement does not have a previous measurement, so its Rate of Climb is not calculated.

---

## Flight Phase Classification

Flight phase is determined using altitude, velocity and Rate of Climb.

The application currently identifies:

- `PARKED`
- `GROUND`
- `CLIMB`
- `CRUISE`
- `DESCENT`

The classification logic is intentionally simplified.

For example, an aircraft located near ground level with very low velocity can be classified as `PARKED`, while an aircraft near ground level with a higher velocity is classified as `GROUND`.

For airborne measurements, the Rate of Climb is used to distinguish between climb, cruise and descent.

This classification is designed for educational flight-data analysis and should not be interpreted as a certified flight-state determination system.

---

## Analysis Statistics

For each flight analysis, the application calculates:

- total duration;
- maximum altitude;
- maximum velocity;
- maximum Mach number;
- maximum Rate of Climb;
- minimum Rate of Climb.

These statistics provide a quick overview of the analyzed flight before the complete processed dataset is displayed.

---

## Data Visualization

Matplotlib is used to generate five graphical representations:

- Altitude vs Time
- Velocity vs Time
- Mach Number vs Time
- Dynamic Pressure vs Time
- Rate of Climb vs Time

The plots allow the evolution of the flight to be understood more easily than from numerical values alone.

The graphs are generated in memory and displayed directly in the Results page.

![Flight Charts](docs/images/charts.png)

---

## Analysis History

Flight analyses are stored locally using SQLite.

The History page allows the user to:

- view previously created analyses;
- see when an analysis was created;
- see how many measurements it contains;
- return to the Measurements page;
- reopen its Results page;
- delete the analysis.

![Analysis History](docs/images/history.png)

Deleting an analysis also removes the measurements associated with it.

---

## Technologies Used

### Backend

- Python
- Flask
- Flask-SQLAlchemy
- Flask-WTF
- WTForms

### Engineering Calculations

- NumPy

### Data Visualization

- Matplotlib

### Database

- SQLite
- SQLAlchemy ORM

### Frontend

- HTML
- CSS
- Bootstrap
- Jinja2

### Testing

- pytest

---

## Project Structure

```text
aircraft-flight-analysis-app/
│
├── app/
│   ├── __init__.py
│   ├── forms.py
│   ├── models.py
│   ├── routes.py
│   │
│   ├── services/
│   │   ├── __init__.py
│   │   ├── analysis.py
│   │   ├── calculations.py
│   │   ├── charts.py
│   │   └── validation.py
│   │
│   ├── templates/
│   │   ├── base.html
│   │   ├── home.html
│   │   ├── new_analysis.html
│   │   ├── measurements.html
│   │   ├── results.html
│   │   └── history.html
│   │
│   └── static/
│       └── css/
│           └── style.css
│
├── docs/
│   └── images/
│       ├── home.png
│       ├── new_analysis.png
│       ├── measurements.png
│       ├── results_summary.png
│       ├── results_table.png
│       ├── charts.png
│       ├── history.png
│       └── tests.png
│
├── instance/
│
├── tests/
│   ├── conftest.py
│   ├── test_calculations.py
│   ├── test_models.py
│   ├── test_routes.py
│   └── test_validation.py
│
├── .gitignore
├── config.py
├── README.md
├── requirements.txt
└── run.py
```

---

## Application Architecture

The application separates the web interface from the engineering calculations.

### `routes.py`

Controls navigation and HTTP requests between the main application pages.

### `forms.py`

Defines the forms used for creating analyses and adding measurements.

### `models.py`

Defines the SQLAlchemy database models.

### `calculations.py`

Contains unit conversions and the main engineering equations.

### `analysis.py`

Contains flight-phase classification, statistical functions and processing of complete analyses.

### `validation.py`

Contains additional validation rules for flight measurements.

### `charts.py`

Generates the Matplotlib charts displayed on the Results page.

This separation makes the project easier to understand, test and maintain.

---

## Database Model

The application uses two main database entities.

### FlightAnalysis

Represents one complete analysis.

It stores information such as:

- unique ID;
- analysis name;
- creation time.

### Measurement

Represents one measurement belonging to a flight analysis.

It stores:

- time;
- altitude;
- velocity;
- temperature;
- pressure;
- reference to the corresponding flight analysis.

The relationship can be represented as:

```text
FlightAnalysis
      │
      │ 1
      │
      └────────── N
                Measurement
```

One analysis can therefore contain multiple measurements.

---

## Installation

### 1. Clone the Repository

```bash
git clone <repository-url>
cd aircraft-flight-analysis-app
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

### 3. Activate the Virtual Environment

On Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

If PowerShell prevents script execution, the execution policy can be changed only for the current terminal session:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure the Application

Create a `.env` file in the root directory:

```text
SECRET_KEY=your-secret-key
```

A random development key can be generated with:

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

### 6. Run the Application

```bash
python run.py
```

Then open:

```text
http://127.0.0.1:5000
```

in a web browser.

---

## Localhost Availability

The current version of Flight Analyzer is **not hosted on a public web server**.

When:

```bash
python run.py
```

is executed, Flask starts the application locally.

The application can then be accessed from the same computer at:

```text
http://127.0.0.1:5000
```

or:

```text
http://localhost:5000
```

This means that the GitHub repository contains the complete source code, screenshots and instructions necessary to run the application, but the application itself **cannot currently be opened directly from the Internet**.

A public cloud deployment may be added in the future.

---

## Typical Workflow

The normal workflow is:

```text
Home
  ↓
New Analysis
  ↓
Measurements
  ↓
Automatic calculations
  ↓
Results
  ↓
Statistics
  ↓
Flight Parameters
  ↓
Charts
  ↓
History
```

The History page can later be used to reopen previous analyses.

---

## Testing

The application contains an automated pytest suite covering the main components of the project.

Tests include:

- engineering calculations;
- unit conversions;
- input validation;
- SQLAlchemy models;
- database relationships;
- cascade deletion;
- Flask routes;
- analysis creation;
- measurement creation;
- invalid measurement sequences;
- Results page;
- History page;
- analysis deletion.

Tests can be executed using:

```bash
python -m pytest -v
```

Current result:

```text
30 passed
```

![Automated Tests](docs/images/tests.png)

---

## Input Validation

The application includes validation for several invalid input conditions.

Examples include:

- temperature below absolute zero;
- pressure less than or equal to zero;
- negative velocity;
- negative time;
- measurement times that are not strictly increasing.

The purpose of these checks is to prevent invalid values from reaching the calculation functions and to maintain a coherent sequence of flight measurements.

---

## Limitations

Flight Analyzer is an educational engineering application.

It is not intended to replace certified aircraft performance software, flight-test systems or professional certification tools.

Current limitations include:

- manually entered measurements;
- simplified flight-phase thresholds;
- no direct connection to aircraft sensors or live flight-data sources;
- atmospheric conditions supplied manually by the user;
- local SQLite storage;
- localhost-only execution;
- no current public deployment.

---

## Possible Future Improvements

Possible future developments include:

- CSV file import;
- CSV or PDF result export;
- automatic standard-atmosphere calculations based on altitude;
- additional aerodynamic parameters;
- interactive graphical visualization;
- direct integration with external flight-data sources;
- user accounts;
- cloud database storage;
- public web deployment.

These improvements are not required for the current version but represent possible directions for extending the application.

---

## Development Assistance and AI Disclosure

OpenAI ChatGPT was used as a development and learning assistant during this project.

The project was developed interactively rather than by requesting a complete finished application in a single step.

AI assistance was used for several specific purposes, including:

- explaining Flask concepts such as the application factory, routes, Blueprints and templates;
- explaining how Flask, SQLAlchemy and Flask-WTF interact;
- discussing the organization of the project into separate modules;
- reviewing Python code written during development;
- identifying and explaining bugs;
- suggesting improvements to validation and application flow;
- assisting with SQLAlchemy database integration;
- drafting much of the HTML/CSS interface, since frontend development was not the primary learning focus of the project;
- assisting with the integration between Flask routes and the HTML templates;
- helping structure and review the automated pytest suite;
- reviewing Git and repository-security practices;
- helping prepare the project README and supporting documentation.

The aerospace calculations and the original flight-data analysis concept were based on an earlier project developed before the Flask application.

During the current project, the existing analysis logic was reviewed, expanded and integrated into a larger software architecture.

Some features were also refined during the development process. One example is the introduction of the `PARKED` flight phase, which was added to distinguish an essentially stationary aircraft from an aircraft moving on the ground.

ChatGPT was therefore used as a **teaching, code-review, debugging and development-support tool**.

The purpose of this workflow was not only to obtain working code, but also to understand the architecture, calculations and programming concepts used throughout the project.

---

## Project Status

The current application is functionally complete for its intended scope.

Current automated test status:

```text
30 passed
```

The application has been manually tested using a complete demonstration flight containing ground movement, climb, cruise and descent phases.

The repository is prepared for portfolio presentation and local execution.

A public deployment is not currently active, so the application must be cloned and run locally to be used.