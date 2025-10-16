import csv
import os


def read_csv(file_path):
    data = []
    with open(file_path, mode="r", newline="", encoding="utf-8") as file:
        csv_reader = csv.reader(file)
        headers = next(csv_reader)
        for row in csv_reader:
            data.append(row)
    return headers, data


def get_file_path(file_address):
    return os.getcwd() + "\\src" + "\\ai_chatbot" + "\\uploads" + file_address
