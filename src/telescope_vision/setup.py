from setuptools import setup

package_name = "telescope_vision"

setup(
    name=package_name,
    version="0.0.0",
    packages=[package_name],
    install_requires=[
        "setuptools",
    ],
    zip_safe=True,
    maintainer="pranav",
    maintainer_email="pranavkasande@gmail.com",
    description="Vision package for robotic telescope",
    license="Apache-2.0",
    entry_points={
        "console_scripts": [
            "detector_demo = telescope_vision.detector_demo:main",
        ],
    },
)