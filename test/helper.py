import os
import uuid
import shutil


class Helper:

    ###########################################################
    # Check Allowed File
    ###########################################################

    @staticmethod
    def allowed_file(filename, allowed_extensions):

        if "." not in filename:
            return False

        extension = filename.rsplit(".", 1)[1].lower()

        return extension in allowed_extensions

    ###########################################################
    # Create Folder
    ###########################################################

    @staticmethod
    def create_folder(path):

        os.makedirs(path, exist_ok=True)

    ###########################################################
    # Generate Unique Filename
    ###########################################################

    @staticmethod
    def unique_filename(filename):

        extension = filename.rsplit(".", 1)[1]

        return f"{uuid.uuid4().hex}.{extension}"

    ###########################################################
    # Format Percentage
    ###########################################################

    @staticmethod
    def percentage(score):

        return f"{score*100:.2f}%"

    ###########################################################
    # File Size
    ###########################################################

    @staticmethod
    def file_size(file_path):

        size = os.path.getsize(file_path)

        if size < 1024:
            return f"{size} Bytes"

        elif size < 1024 * 1024:
            return f"{size/1024:.2f} KB"

        else:
            return f"{size/(1024*1024):.2f} MB"

    ###########################################################
    # Clear Folder
    ###########################################################

    @staticmethod
    def clear_folder(folder):

        if not os.path.exists(folder):
            return

        for item in os.listdir(folder):

            path = os.path.join(folder, item)

            try:

                if os.path.isfile(path):

                    os.remove(path)

                elif os.path.isdir(path):

                    shutil.rmtree(path)

            except Exception:

                pass

    ###########################################################
    # Generate Pair Labels
    ###########################################################

    @staticmethod
    def pair_labels(filenames):

        labels = []

        for i in range(len(filenames)):

            for j in range(i + 1, len(filenames)):

                labels.append(
                    f"{filenames[i]} ↔ {filenames[j]}"
                )

        return labels

    ###########################################################
    # Pair Similarity Scores
    ###########################################################

    @staticmethod
    def pair_scores(similarity_matrix):

        scores = []

        rows = len(similarity_matrix)

        for i in range(rows):

            for j in range(i + 1, rows):

                scores.append(
                    round(
                        similarity_matrix[i][j] * 100,
                        2
                    )
                )

        return scores