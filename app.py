from pathlib import Path
from tempfile import TemporaryDirectory

from flask import Flask, jsonify, request

from transaction_count import MRFraudTransactionCount

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 1_000_000


@app.route("/process", methods=["POST"])
def process_data():
    data = request.get_json(silent=True)
    transactions = data.get("transactions") if isinstance(data, dict) else None

    if not isinstance(transactions, list):
        return jsonify(error="Provide a transactions list."), 400

    for record in transactions:
        if not isinstance(record, str) or "\n" in record or "\r" in record:
            return jsonify(error="Each transaction must be a single line."), 400

        fields = record.split(",")
        if len(fields) != 3 or fields[2].strip() not in {"0", "1"}:
            return jsonify(error="Use the format ID,Amount,IsFraud."), 400

    fraud_count = 0

    if transactions:
        with TemporaryDirectory() as directory:
            input_path = Path(directory) / "transactions.csv"
            with input_path.open("w", encoding="utf-8") as input_file:
                for record in transactions:
                    input_file.write(record + "\n")

            job = MRFraudTransactionCount(args=[str(input_path)])
            with job.make_runner() as runner:
                runner.run()
                for key, value in job.parse_output(runner.cat_output()):
                    if key == "fraud":
                        fraud_count = value

    return jsonify(fraudulent_transactions=fraud_count)


if __name__ == "__main__":
    app.run()