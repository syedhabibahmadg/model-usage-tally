# Model Usage Tally

Group local model usage exports by model name. The report gives request counts and input/output token totals without printing any other fields.

Clone the repository and run with Python 3.10 or later. No dependencies are required.

    python -B usage_total.py sample.jsonl

The example reports two requests, 30 input tokens and 10 output tokens for local-a. Provide UTF-8 JSON Lines with model, input_tokens, and output_tokens fields. Tokens must be nonnegative integers. Blank lines are skipped. Invalid input exits with status 2.

Run tests with `python -B -m unittest -v`.
