# pylint: disable=import-outside-toplevel
# pylint: disable=line-too-long
# flake8: noqa
"""
Escriba el codigo que ejecute la accion solicitada en cada pregunta.
"""


import os
import zipfile
import pandas as pd

def pregunta_01():
    # Ruta del zip original
    zip_path = "files/input.zip"
    input_dir = "files/input"
    output_dir = "files/output"

    # Crear la carpeta output si no existe
    os.makedirs(output_dir, exist_ok=True)

    # Si la carpeta input no existe, descomprimir
    if not os.path.exists(input_dir):
        with zipfile.ZipFile(zip_path, "r") as z:
            z.extractall("files/")

    # Función para recorrer carpetas y armar un dataframe
    def build_dataset(split_name):
        base_path = os.path.join(input_dir, split_name)

        registros = []

        # Cada carpeta tiene: positive / negative / neutral
        for sentiment in ["negative", "positive", "neutral"]:
            folder = os.path.join(base_path, sentiment)

            for filename in sorted(os.listdir(folder)):
                if filename.endswith(".txt"):
                    filepath = os.path.join(folder, filename)

                    with open(filepath, "r", encoding="utf-8") as f:
                        phrase = f.read().strip()

                    registros.append({
                        "phrase": phrase,
                        "target": sentiment
                    })

        return pd.DataFrame(registros)

    # Crear datasets
    train_df = build_dataset("train")
    test_df = build_dataset("test")

    # Guardar en output
    train_df.to_csv(os.path.join(output_dir, "train_dataset.csv"), index=False)
    test_df.to_csv(os.path.join(output_dir, "test_dataset.csv"), index=False)

