# Data Centre Rack Deployment Tracker

A small Python portfolio project for tracking rack deployment progress across sites.

## Why I built it
In data centre operations, deployment work can involve many racks, teams and handovers. This demo shows how I would model that workflow clearly: rack status, site, blockers, owner and time saved by standardising checks.

> Portfolio demo using sample data only. It contains no employer systems, customer data or confidential information. Development was AI-assisted; I reviewed the design, tested the behaviour and can explain the code.

## Features
- Add and update rack deployment records
- Filter by site or status
- Summarise completion, blockers and estimated minutes saved
- CSV import/export
- Unit tests

## Run
```bash
python3 tracker.py summary sample_racks.csv
python3 -m unittest
```

## Skills shown
Python, data modelling, CSV processing, CLI design, testing, operational reporting.
