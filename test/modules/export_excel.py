class ExcelExporter:

    def save(

        self,

        dataframe,

        filename="reports/similarity.xlsx"

    ):

        dataframe.to_excel(

            filename,

            index=True

        )

        return filename