# AutoCoder Benchmarks

This repository contains multiple benchmark tasks for testing simple data-processing logic using Python.

## Structure

Each benchmark folder (e.g., `eligibility_check/`, `stock_tracking/`, `profile_update/`, `simple_order_processing/`) contains:

- `main.py` — main Python script to run the benchmark
- `input.json` — sample input data
- `expected_output.json` — reference expected output
- `blueprint.json` — component-based pipeline definition (for reference only)

## How to Run

Navigate to the benchmark folder and run:

```bash
python main.py
```

Example:

```bash
cd benchmarks/stock_tracking
python main.py
```

The output will be printed to the console and written to `output.json`.

## Notes

- `expected_output.json` is provided for comparison purposes but is not automatically checked.
- `blueprint.json` shows the pipeline components used by the framework version, but running `main.py` does not require it.
