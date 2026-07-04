import json
import os
import numpy as np

FILE = os.path.expanduser(
    "~/ros2_ws/src/telescope_control/telescope_control/data/alignment.json"
)


def save_alignment(alignment):

    data = {
        "aligned": alignment.aligned,
        "rotation": alignment.model.rotation.tolist(),
    }

    with open(FILE, "w") as f:
        json.dump(data, f, indent=4)


def load_alignment(alignment):

    if not os.path.exists(FILE):
        return

    with open(FILE) as f:
        data = json.load(f)

    alignment.aligned = data.get("aligned", False)

    if "rotation" in data:
        alignment.model.rotation = np.array(
            data["rotation"]
        )
    else:
        # Old alignment file or missing field
        alignment.model.rotation = np.eye(3)