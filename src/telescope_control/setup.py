from setuptools import find_packages, setup

package_name = "telescope_control"

setup(
    name=package_name,
    version="0.0.0",
    packages=find_packages(exclude=["test"]),
    data_files=[
        (
            "share/ament_index/resource_index/packages",
            ["resource/" + package_name],
        ),
        (
            "share/" + package_name,
            ["package.xml"],
        ),
    ],
    install_requires=[
        "setuptools",
    ],
    zip_safe=True,
    maintainer="pranav",
    maintainer_email="pranavkasande@gmail.com",
    description="Telescope control nodes",
    license="Apache-2.0",
    extras_require={
        "test": ["pytest"],
    },
    entry_points={
        "console_scripts": [
            "move_mount = telescope_control.move_mount:main",
            "goto_angles = telescope_control.goto_angles:main",
            "goto_object = telescope_control.goto_object:main",
            "tracker = telescope_control.tracker:main",
            "telescope_manager = telescope_control.telescope_manager:main",
            "align_star = telescope_control.align_star:main",
            "align_session = telescope_control.align_session:main",
            "joint_monitor = telescope_control.joint_monitor:main",
        ],
    },
)