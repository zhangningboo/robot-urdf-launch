### galbot_urdf_launch

```shell
$ mkdir -p galbot_urdf_ws/src
$ pushd galbot_urdf_ws/src
$ git clone 
$ cd /docker
$ podman build -t ros2-humble:foxglove-gui .
$ popd
$ podman run -d \
  -p 8000:8000 \
  -p 8765:8765 \
  -p 2222:22 \
  -v galbot_urdf_ws:/galbot_urdf_ws:rw \
  --name ros2-humble-foxglove-gui \
  ros2-humble:foxglove-gui

$ podman exec -it ros2-humble-foxglove-gui zsh

$ pushd galbot_urdf_ws
$ colcon build
$ source install/setup.bash
$ ros2 launch galbot_urdf_launch urdf.launch.py
```


### foxglove
```shell
$ podman build -t registry.cn-hangzhou.aliyuncs.com/zhangningboo/linux_arm64_v8_ros:ros2-humble-ros-base-foxglove-gui .

$ podman run -d \
  -p 8000:8000 \
  -p 8765:8765 \
  -p 2222:22 \
  --name ros2-humble-ros-base-foxglove-gui \
  registry.cn-hangzhou.aliyuncs.com/zhangningboo/linux_arm64_v8_ros:ros2-humble-ros-base-foxglove-gui

$ podman exec -it ros2-humble-ros-base-foxglove-gui zsh
```
