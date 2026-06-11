from example_interfaces.srv import AddTwoInts
import rclpy
from rclpy.node import Node
import sys


class AddTwoIntsClient(Node):
    def __init__(self):
        super().__init__('add_two_ints_client')
        self.client = self.create_client(AddTwoInts, 'add_two_ints')

        if not self.client.wait_for_service(timeout_sec=3.0):
            self.get_logger().error('等不到加法服务器！先启动 server 再试。')
            return

        self.send_request(int(sys.argv[1]), int(sys.argv[2]))

    def send_request(self, a, b):
        request = AddTwoInts.Request()
        request.a = a
        request.b = b

        self.future = self.client.call_async(request)
        self.future.add_done_callback(self.callback)

    def callback(self, future):
        response = future.result()
        self.get_logger().info(f'结果: {response.sum}')
        rclpy.shutdown()


def main(args=None):
    rclpy.init(args=args)
    node = AddTwoIntsClient()
    rclpy.spin(node)


if __name__ == '__main__':
    main()
