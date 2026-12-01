# cloud-computing-lab
The two Python files for the Cloud Computing lab: 1. transaction_count.py contains the MRFraudTransactionCount MapReduce job that counts flagged transactions. 2. app.py contains the Flask /process endpoint that calls the job and returns the count.
The /process endpoint returned fraudulent_transactions: 1
Transaction 101 had a fraud flag of 1, and transaction 102 had a flag of 0. Flask passed the records to the MapReduce job and returned the correct count.
