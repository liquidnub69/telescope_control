from telescope_control.pointing_model import PointingModel


class AlignmentState:

    def __init__(self):

        self.aligned = False

        # Legacy offsets
        self.az_offset = 0.0
        self.alt_offset = 0.0

        # New pointing model
        self.model = PointingModel()