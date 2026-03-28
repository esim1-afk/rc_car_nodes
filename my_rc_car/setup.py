from setuptools import find_packages, setup
from glob import glob
import os

package_name = 'my_rc_car'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'launch'), glob(os.path.join('launch', '*.py'))),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='esther',
    maintainer_email='esim1@ualberta.ca',
    description='rc car nodes',
    license='Apache License 2.0',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'canbus_node = src.canbus_node:main',
            'driver_node = src.driver_node:main',
        ],
    },
)
