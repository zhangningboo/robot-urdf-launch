### robot-urdf-launch

```shell
$ mkdir -p robot_urdf_ws/src
$ pushd robot_urdf_ws/src
$ git clone https://github.com/zhangningboo/robot-urdf-launch.git
$ cd robot-urdf-launch/docker
$ podman build -t ros2-humble:foxglove-gui .
$ popd
$ podman run -d \
  -p 8000:8000 \
  -p 8765:8765 \
  -p 2222:22 \
  -v robot-urdf-launch:/robot_urdf_ws/src/robot-urdf-launch:rw \
  --name ros2-humble-foxglove-gui \
  ros2-humble:foxglove-gui

$ podman exec -it ros2-humble-foxglove-gui zsh

$ pushd /robot_urdf_ws
$ colcon build
$ source install/setup.zsh
$ ros2 launch robot_urdf_launch urdf.launch.py
```
![foxglove](assets/foxglove-galbot-g1.png)
