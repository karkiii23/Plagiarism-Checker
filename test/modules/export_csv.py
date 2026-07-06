class CSVExporter:

    def save(

        self,

        dataframe,

        filename="reports/similarity.csv"

    ):

        dataframe.to_csv(

            filename,

            index=True

        )

        return filename