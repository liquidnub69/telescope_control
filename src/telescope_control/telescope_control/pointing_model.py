import numpy as np

from telescope_control.geometry import (
    altaz_to_vector,
    vector_to_altaz,
)


class PointingModel:

    def __init__(self):

        self.rotation = np.eye(3)

        self.expected = []
        self.observed = []

    def add_alignment_pair(
        self,
        expected,
        observed,
    ):

        self.expected.append(expected)
        self.observed.append(observed)

    def clear(self):

        self.expected.clear()
        self.observed.clear()

        self.rotation = np.eye(3)

    def number_of_alignment_stars(self):

        return len(self.expected)

    def ready(self):

        return self.number_of_alignment_stars() >= 2

    def compute_rotation(self):

        if not self.ready():
            return

        A = np.array(self.expected).T
        B = np.array(self.observed).T

        H = A @ B.T

        U, _, Vt = np.linalg.svd(H)

        R = Vt.T @ U.T

        if np.linalg.det(R) < 0:
            Vt[2, :] *= -1
            R = Vt.T @ U.T

        self.rotation = R

    def apply(self, vector):

        return self.rotation @ vector

    def correct(
        self,
        azimuth,
        altitude,
    ):

        vector = altaz_to_vector(
            azimuth,
            altitude,
        )

        corrected = self.apply(vector)

        return vector_to_altaz(corrected)