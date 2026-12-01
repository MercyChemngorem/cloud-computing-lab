from mrjob.job import MRJob


class MRFraudTransactionCount(MRJob):
    def mapper(self, _, line):
        fields = line.split(",")
        if len(fields) == 3 and fields[2].strip() == "1":
            yield "fraud", 1

    def reducer(self, key, values):
        yield key, sum(values)


if __name__ == "__main__":
    MRFraudTransactionCount.run()