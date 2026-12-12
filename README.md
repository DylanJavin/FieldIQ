# FieldIQ

FieldIQ is a Python prototype that checks sample equipment temperatures and flags equipment that may need inspection. I started it because my background in aircraft maintenance got me interested in how software can help technicians spot problems earlier.

## What it does today

- Checks four sample equipment records.
- Flags temperatures above 80°C and marks temperatures at or below 80°C as normal.
- Prints each item’s status and a count of how many were flagged.

The 80°C threshold is just a demo rule, not a real maintenance standard. This version uses sample data, not live sensors.

## Run it

You’ll need Python 3. No extra packages are required. From the repository folder, run:

```bash
python main.py
```

A few lines from the output:

```text
Motor: 85°C - Needs inspection
Pump: 62°C - Normal
```

The sample run flags three of the four items.

## What I’m working toward

I want to load equipment records from a CSV and add tests for the inspection rule, starting with 80°C and 81°C. Longer term, I’d like to explore whether machine learning can spot unusual readings over time and build a simple iOS app to display the results.
