# -*- coding: utf-8 -*-

import urllib.request
from skimage import io, img_as_float
from skimage.util import invert
import numpy as np
import os



class Uebung_0():

    @staticmethod
    def aufg_1():
        """
        Diese Funktion gibt das Ergebnis der Aufgabe 1 aus.
        """
        print("Herzlichen Glückwunsch! Du hast Aufgabe 1 der Zusatzübung erfolgreich abgeschlossen.")

    @staticmethod
    def aufg_2_get_ct(use_lokal=True):
        """
        Diese Funktion lädt ein CT-Scan von https://commons.wikimedia.org/wiki/File:Renal_cyst_MRI.jpg herunter
        und gibt diesen als Numpy Array zurück.

        :return: CT-Scan als Numpy array
        """
        base_dir = os.path.dirname(__file__)
        filename = os.path.join(base_dir, 'data', 'Renal_cyst_MRI.jpg')

        if not os.path.exists(filename):
            raise FileNotFoundError(f"Die Datei wurde nicht gefunden unter: {filename}")

        print(f'Bild {filename} wurde erfolgreich geladen')

        return img_as_float(io.imread(filename, as_gray=True))

    @staticmethod
    def aufg_2_test(input_img):
        """
        Diese Funktion testet, ob Aufgabe 2 korrekt gelöst wurde. Als Parameter erwartet sie den invertierten CT-Scan.

        :param input_img: Numpy Array des invertierten CT-Scans
        :return: True wenn die Aufgabe korrekt gelöst wurde, ansonsten False
        """

        return np.allclose(input_img, invert(Uebung_0.aufg_2_get_ct()))
