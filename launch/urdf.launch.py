from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import (
    Command,
    LaunchConfiguration,
    PathJoinSubstitution,
)
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():

    # -------------------------
    # model（相对路径）
    # -------------------------
    model_arg = DeclareLaunchArgument(
        'model',
        default_value='urdf/galbot_one_golf.urdf',
        description='Relative path inside robot package'
    )

    # -------------------------
    # mesh path（可选 override）
    # -------------------------
    mesh_path_arg = DeclareLaunchArgument(
        'mesh_path',
        default_value=PathJoinSubstitution([
            FindPackageShare('robot_urdf_launch'),
            'meshes'
        ])
    )

    # -------------------------
    # 拼接 URDF / Xacro 完整路径
    # -------------------------
    urdf_path = PathJoinSubstitution([
        FindPackageShare('robot_urdf_launch'),
        LaunchConfiguration('model')
    ])

    # -------------------------
    # xacro 解析
    # -------------------------
    robot_description = ParameterValue(
        Command([
            'xacro',
            ' ',
            urdf_path,
            ' ',
            'mesh_path:=',
            LaunchConfiguration('mesh_path')
        ]),
        value_type=str
    )

    # -------------------------
    # robot_state_publisher
    # -------------------------
    robot_state_publisher_node = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        output='screen',
        parameters=[{
            'robot_description': robot_description
        }]
    )

    return LaunchDescription([
        model_arg,
        mesh_path_arg,
        robot_state_publisher_node
    ])