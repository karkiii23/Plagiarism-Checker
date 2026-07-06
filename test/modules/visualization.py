import os
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


class Visualization:

    def __init__(self):

        self.output_folder = "static/images"

        os.makedirs(self.output_folder, exist_ok=True)

    ############################################################
    # Heatmap
    ############################################################

    def heatmap(
        self,
        similarity_matrix,
        filenames
    ):

        fig, ax = plt.subplots(figsize=(8, 6))

        image = ax.imshow(
            similarity_matrix,
            cmap="YlOrRd",
            interpolation="nearest"
        )

        ax.set_xticks(range(len(filenames)))
        ax.set_yticks(range(len(filenames)))

        ax.set_xticklabels(
            filenames,
            rotation=45,
            ha="right"
        )

        ax.set_yticklabels(filenames)

        for i in range(len(filenames)):

            for j in range(len(filenames)):

                ax.text(
                    j,
                    i,
                    f"{similarity_matrix[i][j]*100:.1f}%",
                    ha="center",
                    va="center",
                    color="black",
                    fontsize=9
                )

        plt.colorbar(image)

        plt.title("Document Similarity Heatmap")

        plt.tight_layout()

        heatmap_path = os.path.join(
            self.output_folder,
            "heatmap.png"
        )

        plt.savefig(
            heatmap_path,
            dpi=300,
            bbox_inches="tight"
        )

        plt.close()

        return heatmap_path

    ############################################################
    # Pairwise Bar Chart
    ############################################################

    def similarity_chart(
        self,
        pair_labels,
        similarity_scores
    ):

        plt.figure(figsize=(10, 5))

        bars = plt.bar(
            pair_labels,
            similarity_scores
        )

        plt.ylim(0, 100)

        plt.xlabel("Document Pair")

        plt.ylabel("Similarity (%)")

        plt.title("Pairwise Similarity Scores")

        plt.xticks(rotation=30)

        plt.grid(
            axis="y",
            linestyle="--",
            alpha=0.4
        )

        # Show value on each bar
        for bar in bars:

            height = bar.get_height()

            plt.text(
                bar.get_x() + bar.get_width() / 2,
                height + 1,
                f"{height:.1f}%",
                ha="center",
                fontsize=9
            )

        plt.tight_layout()

        chart_path = os.path.join(
            self.output_folder,
            "pairwise_bar_chart.png"
        )

        plt.savefig(
            chart_path,
            dpi=300,
            bbox_inches="tight"
        )

        plt.close()

        return chart_path
############################################################
# Similarity Table
############################################################
    def similarity_table(
        self,
        similarity_matrix,
        filenames
    ):

        table = pd.DataFrame(

            similarity_matrix * 100,

            index=filenames,

            columns=filenames

        )

        return table.round(2)
