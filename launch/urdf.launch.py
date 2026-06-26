from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import Command, LaunchConfiguration
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue
from launch_ros.substitutions import FindPackageShare
from launch.substitutions import PathJoinSubstitution


def generate_launch_description():
    
    default_model_path = PathJoinSubstitution([
        FindPackageShare('galbot_urdf_launch'),
        'urdf',
        'galbot_one_golf.urdf'
    ])
    
    model_arg = DeclareLaunchArgument(
        'model',
        default_value=default_model_path
    )
    
    robot_description = ParameterValue(
        Command([
            'xacro ',
            LaunchConfiguration('model'),
            ' mesh_path:=',
            PathJoinSubstitution([
                FindPackageShare('galbot_urdf_launch'),
                'meshes'
            ])
        ]),
        value_type=str
    )
    
    robot_state_publisher = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        # package='joint_state_publisher',
        # executable='joint_state_publisher',
        parameters=[{
            'robot_description': robot_description
        }]
    )

    return LaunchDescription([
        model_arg,
        robot_state_publisher
    ])