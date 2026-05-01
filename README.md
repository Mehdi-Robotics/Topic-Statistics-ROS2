# Topic Statistics ROS2

Calcul de statistiques en temps réel sur un topic ROS2 : minimum, maximum, moyenne, écart-type et fréquence de publication.

## Prérequis

- ROS2 Jazzy

## Structure

```
src/
└── topic_statistics_ros2/
    └── topic_statistics_ros2/
        ├── sensor_publisher.py     # Publie des données capteur simulées (distribution gaussienne)
        └── stats_subscriber.py     # Calcule et affiche les statistiques toutes les 5 secondes
```

## Build

```bash
source /opt/ros/jazzy/setup.bash
git clone https://github.com/Mehdi-Robotics/Topic-Statistics-ROS2.git
cd Topic-Statistics-ROS2

colcon build
source install/setup.bash
```

## Lancement

**Terminal 1 — publisher de données capteur :**
```bash
source install/setup.bash
ros2 run topic_statistics_ros2 sensor_publisher
```

**Terminal 2 — subscriber avec statistiques :**
```bash
source install/setup.bash
ros2 run topic_statistics_ros2 stats_subscriber
```

## Comportement attendu

Le subscriber affiche un rapport toutes les 5 secondes :

```
[stats_subscriber] ======= Rapport (50 echantillons) =======
[stats_subscriber]   Minimum    : 1.8432
[stats_subscriber]   Maximum    : 8.7291
[stats_subscriber]   Moyenne    : 4.9874
[stats_subscriber]   Ecart-type : 1.4923
[stats_subscriber]   Frequence  : 9.98 Hz
[stats_subscriber] ==========================================
```

Vérifier la fréquence du topic :
```bash
ros2 topic hz /sensor_data
ros2 topic echo /sensor_data
```
