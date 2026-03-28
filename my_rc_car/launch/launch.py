import launch
from launch_ros.actions import Node

def generate_launch_description():
    
    joy_node = Node(
        package='joy',
        executable='joy_node',
        name='joy_node'
    )
    
    driver_node = Node(
        package='rc_car',
        executable='xbox_node',
        name='xbox_node',
        output='screen'
    )
    
    can_node = Node(
        package='rc_car',
        executable='can_node',
        name='can_node'
    )

    return launch.LaunchDescription([
        joy_node,
        driver_node,
        can_node
    ])


if __name__ == '__main__':
    generate_launch_description()