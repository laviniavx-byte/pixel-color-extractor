# -*- coding: utf-8 -*-
"""
PIXEL COLOR EXTRACTOR - ARDUINO
Conversor de imagens em instruções para matriz de LEDs.
"""

from PIL import Image
from tkinter import Tk, filedialog
from pathlib import Path


# Converter RGB para hexadecimal
def rgb2hex(r, g, b):
    return '{:02X}{:02X}{:02X}'.format(r, g, b)


def converter_imagem():

    # Abrir janela para selecionar imagem
    root = Tk()
    root.withdraw()

    caminho = filedialog.askopenfilename(
        title="Selecione uma imagem",
        filetypes=[
            ("Imagens", "*.png *.jpg *.jpeg *.bmp"),
            ("Todos os arquivos", "*.*")
        ]
    )

    if not caminho:
        print("Nenhuma imagem selecionada.")
        return

    caminho = Path(caminho)

    # Abrir imagem
    im = Image.open(caminho).convert("RGBA")

    coluna, linha = im.size
    pixel = im.load()

    # Nome do arquivo de saída
    arquivo_saida = caminho.parent / (
        caminho.stem + "_arduino.txt"
    )

    # Gerar código Arduino
    with open(arquivo_saida, 'w', encoding='utf-8') as file:

        n = 0

        for j in range(linha):

            for i in range(coluna):

                r, g, b, a = pixel[i, j]

                # Transparência: LED apagado
                if a == 0:
                    r, g, b = 0, 0, 0

                string = rgb2hex(r, g, b)

                # Organização zigzag
                if j % 2:
                    x = j * coluna + (coluna - i) - 1
                else:
                    x = n

                file.write(
                    "leds[" + str(x) + "] = 0x" +
                    string + ";"
                )

                n += 1

            file.write("\n")

    print("\nCONVERSÃO CONCLUIDA!")
    print("------------------------------")
    print(f"Imagem: {caminho.name}")
    print(f"Largura: {coluna} pixels")
    print(f"Altura: {linha} pixels")
    print(f"Total de LEDs: {coluna * linha}")
    print(f"Arquivo gerado: {arquivo_saida}")
    print("------------------------------")


if __name__ == "__main__":
    converter_imagem()
