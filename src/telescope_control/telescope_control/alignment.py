from telescope_control.pointing_model import PointingModel # type: ignore


class AlignmentState:

    def __init__(self):

        # Has the telescope been calibrated?
        self.aligned = False

        # Geometric pointing model
        self.model = PointingModel()