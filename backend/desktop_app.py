import sys
import requests
import matplotlib.pyplot as plt
from PyQt5.QtWidgets import (
    QApplication,
    QWidget,
    QVBoxLayout,
    QPushButton,
    QLabel,
    QFileDialog,
    QMessageBox
)

API_URL = "http://127.0.0.1:8000/upload-csv/"


class CSVUploader(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("CSV Analyzer – FOSSEE Project")
        self.setGeometry(300, 200, 450, 300)

        layout = QVBoxLayout()

        self.info = QLabel("Select a CSV file to analyze")
        self.result = QLabel("")
        self.result.setWordWrap(True)

        self.button = QPushButton("Select CSV File")
        self.button.clicked.connect(self.select_file)

        layout.addWidget(self.info)
        layout.addWidget(self.button)
        layout.addWidget(self.result)

        self.setLayout(layout)

    def select_file(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Select CSV File",
            "",
            "CSV Files (*.csv)"
        )

        if file_path:
            self.info.setText(f"Selected: {file_path}")
            self.upload_csv(file_path)

    def upload_csv(self, file_path):
        try:
            with open(file_path, 'rb') as f:
                files = {'file': f}
                response = requests.post(API_URL, files=files)

            if response.status_code == 200:
                data = response.json()

                text = (
                    f"Total Equipment: {data.get('total_equipment')}\n"
                    f"Avg Flowrate: {data.get('average_flowrate')}\n"
                    f"Avg Pressure: {data.get('average_pressure')}\n"
                    f"Avg Temperature: {data.get('average_temperature')}\n"
                    f"Type Distribution: {data.get('type_distribution')}"
                )

                self.result.setText(text)

                # SHOW BAR CHART
                self.show_type_chart(data["type_distribution"])

            else:
                QMessageBox.critical(self, "Error", response.text)

        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))

    def show_type_chart(self, type_distribution):
        names = list(type_distribution.keys())
        values = list(type_distribution.values())

        plt.figure(figsize=(6, 4))
        plt.bar(names, values)
        plt.xlabel("Equipment Type")
        plt.ylabel("Count")
        plt.title("Equipment Type Distribution")
        plt.show()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = CSVUploader()
    window.show()
    sys.exit(app.exec_())