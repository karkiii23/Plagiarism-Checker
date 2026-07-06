from reportlab.platypus import (
    SimpleDocTemplate,
    Table,
    TableStyle,
    Paragraph,
    Spacer,
    Image
)

from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet


class PDFReport:

    def generate(

        self,

        dataframe,

        heatmap_path,

        filename="reports/Plagiarism_Report.pdf"

    ):

        doc = SimpleDocTemplate(filename)

        styles = getSampleStyleSheet()

        elements = []

        elements.append(
            Paragraph(
                "Advanced Plagiarism Report",
                styles["Heading1"]
            )
        )

        elements.append(Spacer(1, 20))

        data = []

        data.append(
            ["Document"] +
            list(dataframe.columns)
        )

        for row in dataframe.index:

            data.append(
                [row] +
                list(dataframe.loc[row])
            )

        table = Table(data)

        table.setStyle(

            TableStyle([

                ("BACKGROUND",(0,0),(-1,0),colors.grey),

                ("TEXTCOLOR",(0,0),(-1,0),colors.white),

                ("GRID",(0,0),(-1,-1),1,colors.black),

                ("ALIGN",(0,0),(-1,-1),"CENTER"),

                ("BACKGROUND",(0,1),(-1,-1),colors.beige)

            ])

        )

        elements.append(table)

        elements.append(Spacer(1, 20))

        elements.append(Image(
            heatmap_path,
            width=400,
            height=300
        ))

        doc.build(elements)

        return filename