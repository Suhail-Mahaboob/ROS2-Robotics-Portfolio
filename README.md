# ROS 2 Robotics Portfolio 🚀
A project-based journey mastering modern robotics development using ROS 2 Humble and Ubuntu 22.04.

## 🛠️ Workspace Architecture
* **OS:** Ubuntu 22.04 LTS (WSL 2)
* **ROS Distro:** ROS 2 Humble Hawksbill
* **Primary Language:** Python / C++

---

## 📂 Project Roadmap

### 🔹 Project 1: The Virtual Wanderer (Completed)
* **Core Concepts:** Nodes, Topics, Publishers, Custom Client Libraries (`rclpy`).
* **Description:** Developed a standalone control node that interfaces with a differential drive simulator via geometry velocity streams (`geometry_msgs/msg/Twist`).
* **How to Run:**
  ```bash
  ros2 run turtlesim turtlesim_node
  ros2 run my_robot_controller draw_circle
