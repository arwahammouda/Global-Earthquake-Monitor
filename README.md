# Global Earthquake Monitor

## Description
Global Earthquake Monitor is a Python application that retrieves earthquake data from the USGS API and allows users to explore and manage earthquake information.

## Features
- Search for earthquakes.
- Explore earthquakes by country or region.
- Compare two earthquakes.
- Add earthquakes to favorites.
- Display saved favorites.
- Save earthquake data in JSON files.

## Technologies Used
- Python
- Requests
- JSON
- USGS Earthquake API

## Project Structure
- `main.py`: Main program and menu.
- `api.py`: Retrieves earthquake data from the USGS API.
- `recherche.py`: Searches and filters earthquakes.
- `donnees.py`: Saves and loads earthquake data and favorites.

## Installation
Install the required library:

```bash
pip install requests
```

## How to Run
Run the following command:

```bash
python main.py
```

## Data Source
USGS Earthquake API: https://earthquake.usgs.gov/fdsnws/event/1/
