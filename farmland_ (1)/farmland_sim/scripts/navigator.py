from nav2_simple_commander.robot_navigator import BasicNavigator
import rclpy
from geometry_msgs.msg import PoseStamped
import time


def main():
    rclpy.init()

    navigator = BasicNavigator()

    # Wait until Nav2 is active
    navigator.waitUntilNav2Active()

    # Create goal
    goal_pose = PoseStamped()
    goal_pose.header.frame_id = 'map'
    goal_pose.header.stamp = navigator.get_clock().now().to_msg()

    # 🔧 CHANGE THESE VALUES (farm world ke hisaab se)
    goal_pose.pose.position.x = 3.0
    goal_pose.pose.position.y = 0.0
    goal_pose.pose.orientation.w = 1.0

    print("Sending goal...")
    navigator.goToPose(goal_pose)

    # Monitor feedback
    while not navigator.isTaskComplete():
        feedback = navigator.getFeedback()
        if feedback:
            print(f"Distance remaining: {feedback.distance_remaining:.2f}")
        time.sleep(1)

    # Result
    result = navigator.getResult()
    if result == navigator.TaskResult.SUCCEEDED:
        print("✅ Goal reached successfully!")
    elif result == navigator.TaskResult.CANCELED:
        print("⚠️ Goal was canceled")
    else:
        print("❌ Goal failed")

    rclpy.shutdown()


if __name__ == '__main__':
    main()
