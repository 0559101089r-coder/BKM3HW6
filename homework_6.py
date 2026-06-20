import sys

from PyQt5.QtWidgets import (
    QApplication,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QMessageBox,
    QPushButton,
    QVBoxLayout,
    QWidget,
)


rates = {
    "USD": 1,
    "EUR": 1.2,
    "KGS": 87,
}


class CurrencyConverter(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Конвертер валют")
        self.resize(400, 300)

        self.amount_label = QLabel("Введите сумму (USD):")
        self.amount_input = QLineEdit()
        self.result_label = QLabel("Результат:")

        self.convert_kgs_button = QPushButton("Конвертировать в KGS")
        self.convert_eur_button = QPushButton("Конвертировать в EUR")
        self.clear_button = QPushButton("Очистить")

        self.convert_kgs_button.clicked.connect(lambda: self.convert_currency("KGS"))
        self.convert_eur_button.clicked.connect(lambda: self.convert_currency("EUR"))
        self.clear_button.clicked.connect(self.clear_fields)

        button_layout = QHBoxLayout()
        button_layout.addWidget(self.convert_kgs_button)
        button_layout.addWidget(self.convert_eur_button)

        main_layout = QVBoxLayout()
        main_layout.addWidget(self.amount_label)
        main_layout.addWidget(self.amount_input)
        main_layout.addLayout(button_layout)
        main_layout.addWidget(self.clear_button)
        main_layout.addWidget(self.result_label)

        self.setLayout(main_layout)

    def convert_currency(self, target_currency):
        try:
            amount = float(self.amount_input.text())
        except ValueError:
            QMessageBox.warning(
                self,
                "Ошибка",
                "Введите корректное числовое значение.",
            )
            return

        source_currency = "USD"
        result = amount * (rates[target_currency] / rates[source_currency])
        self.result_label.setText(f"Результат: {result:.2f} {target_currency}")

    def clear_fields(self):
        self.amount_input.clear()
        self.result_label.setText("Результат:")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = CurrencyConverter()
    window.show()
    sys.exit(app.exec_())
