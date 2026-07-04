from setuptools import setup
from glob import glob

package_name = "telescope_vision"

setup(
    name=package_name,
    version="0.0.0",
    packages=[package_name],
    data_files=[
        (
            "share/ament_index/resource_index/packages",
            ["resource/" + package_name],
        ),
        (
            "share/" + package_name,
            ["package.xml"],
        ),
        (
            "share/" + package_name + "/data",
            glob("data/*"),
        ),
    ],
    install_requires=[
        "setuptools",
        "ament_index_python",
    ],
    zip_safe=True,
    maintainer="pranav",
    maintainer_email="pranavkasande@gmail.com",
    description="Vision package for robotic telescope",
    license="Apache-2.0",
    entry_points={
        "console_scripts": [
            "detector_demo = telescope_vision.detector_demo:main",
            "camera_subscriber = telescope_vision.camera_subscriber:main",
        ],
    },
)