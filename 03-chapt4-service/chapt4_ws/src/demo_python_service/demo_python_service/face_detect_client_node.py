import rclpy
from rclpy.node import Node
from chapt4_interfrance.srv import FaceDetector
import cv2
from ament_index_python.packages import get_package_share_directory
import os
import face_recognition
from cv_bridge import CvBridge
import time
#这个是客户端，负责给服务端发送请求调用功能，接收响应（结果）

class FaceDetectClientNode(Node):
    def __init__(self):
        super().__init__('face_detect_client_node')
        self.bridge = CvBridge()
        self.defalut_image_path = os.path.join(get_package_share_directory('demo_python_service'), 'resource/default.jpg')
        #打算发送图片的路径，这里用默认图片                                                                                               
        self.client = self.create_client(FaceDetector, 'face_detect')
        #创建客户端                          ↑类型           ↑名字

        self.image = cv2.imread(self.defalut_image_path)
        #把图片识别为cv_image格式，方便后续发送请求
        
    def send_request(self, image):
        #发送请求给服务端
        while not self.client.wait_for_service(timeout_sec=1.0):
            self.get_logger().info('正在等待服务端上线...')
        #看服务端是否在线
        
        request = FaceDetector.Request()
        #创建请求对象
        request.image = self.bridge.cv2_to_imgmsg(self.image, encoding='bgr8')
        #把打算处理的图片转换为ros消息格式，用ros格式发过去。服务端再转换回来处理
        
        future = self.client.call_async(request)
        # 发送异步请求，返回空的future，结果在服务端处理后异步填入
        rclpy.spin_until_future_complete(self, future)
        # 回环等待服务端处理完
        response = future.result()
        # 取出结果另存

        self.get_logger().info('识别耗时: %.3f 秒' % response.use_time)
        self.get_logger().info('识别到的人脸数量: %d' % response.number)

        self.show_response(response)
        #用下面的处理函数
        

    def show_response(self, response):
        #处理响应结果

        for i in range(response.number):
            #      ↑生成一个数字序列，值为括号里的数，从0开始
            top = response.top[i]# →开始在i的几个数遍历
            right = response.right[i]
            bottom =response.bottom[i]
            left = response.left[i]
            cv2.rectangle(self.image, (left, top), (right, bottom), (255, 0, 0), 2)
            #遍历识别到的人脸，给它们画框 

        cv2.imshow('Face_Detecte_Result', self.image)
        cv2.waitKey(0)

def main():
    rclpy.init()
    node = FaceDetectClientNode()
    #                     ↑因为node_name已经写死，所以这里不需要传入参数
    image = node.image
    node.send_request(image)
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == '__main__':
    main()    

