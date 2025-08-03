from setuptools import setup

package_name = 'decawave_uwb'

setup(
    name=package_name,
    version='0.0.1',
    packages=[package_name],
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Your Name',
    maintainer_email='your.email@example.com',
    description='ROS2 package for reading Decawave UWB radio ranges',
    license='MIT',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'uwb_reader = decawave_uwb.uwb_reader:main',
        ],
    },
)