from setuptools import find_packages, setup

package_name = 'topic_statistics_ros2'

setup(
    name=package_name,
    version='0.0.1',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Mehdi-Robotics',
    maintainer_email='mehdi-robotics@users.noreply.github.com',
    description='Calcul de statistiques temps réel sur un topic ROS2',
    license='Apache-2.0',
    entry_points={
        'console_scripts': [
            'sensor_publisher = topic_statistics_ros2.sensor_publisher:main',
            'stats_subscriber = topic_statistics_ros2.stats_subscriber:main',
        ],
    },
)
