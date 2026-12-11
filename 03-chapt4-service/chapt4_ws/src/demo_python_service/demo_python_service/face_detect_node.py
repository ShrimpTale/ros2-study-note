import rclpy
from rclpy.node import Node
from chapt4_interfrance.srv import FaceDetector
#导入自定义消息接口
import cv2
from ament_index_python.packages import get_package_share_directory
import os
import face_recognition
from cv_bridge import CvBridge
#ros与opencv图片接口不同，需用这个转换
import time
#要为自定义消息模块返还识别耗时
#有不会的见上一课

class FaceDetectNode(Node):
    def __init__(self):
        super().__init__('face_detect_node')
        # 之前初始化时括号里是占位符node_name，意为节点名由外部传入
        # 现在直接写死节点名为face_detect_node

        self.services = self.create_service(FaceDetector, 'face_detect', self.detect_face_callback)
        # 用Node的创建服务方法创建服务             ↑消息接口        ↑服务名            ↑回调函数

        self.bridge = CvBridge()
        # 准备好接口转换图片格式

        #self.number_of_times_to_upsample = 1
        #self.model = "hog"
        # 旧：把识别部分中的参数写成FaceDetectNode类的属性，方便后续修改
        
        # 新：把参数声明为ros2参数
        #这样可以实时用ros2 param set xxx xxx修改参数而不修改代码
        #启动时也可以 --ros-args -p xxx:=xxx 直接以指定参数启动
        self.declare_parameter('number_of_times_to_upsample',1)# ←这个是默认值
        self.declare_parameter('model','hog')
        #获取参数
        self.number_of_times_to_upsample = self.get_parameter('number_of_times_to_upsample').value
        self.model = self.get_parameter('model').value

    def shibie(self,image):
        #learn_face_detect.py中的识别部分，去掉了显示图片的部分，改为函数形式

        #image = cv2.imread(cv_image)
        #传进来的就是图片数据，不需要再用cv2.imread()读取
        global face_locations
        face_locations = face_recognition.face_locations(image, number_of_times_to_upsample=self.number_of_times_to_upsample, model=self.model)
        return face_locations

    def detect_face_callback(self, request, response):
            #                         ↑请求     ↑响应
        if request.image.height != 0 and request.image.width != 0: #有新图片传入,判断大小
            #        ↑image是.srv里定义的图片类型
            #python里与逻辑是 and ，不是c里的 &&
            cv_image = self.bridge.imgmsg_to_cv2(request.image,desired_encoding='bgr8')
            #如果有新图片就用之

        else: #如果没有传入图片数据，就用默认图片
            cv_image = cv2.imread(os.path.join(get_package_share_directory('demo_python_service'), 'resource/default.jpg'))

        start_time = time.time()
        # 开始计时
        self.shibie(cv_image)
        # 调用识别函数
        response.use_time = time.time() - start_time
        # 计算识别耗时            ↑当前时间   -   ↑开始时间
        response.number = len(face_locations)
        # 列出识别到的人脸数量 ↑len：字段长度
        
        response.top    = [l[0] for l in face_locations]
        response.right  = [l[1] for l in face_locations]
        response.bottom = [l[2] for l in face_locations]
        response.left   = [l[3] for l in face_locations]
        # 对face_locations里的所有数组（遍历到第l个）,把每个数组里第l[x]个元素拿出来，单独放进最前面的数组a
        #人话：把大的里每个里第[]个拿出来组个新的
        #注：准确来说不是数组，这里出于便于理解目的
        
        return response



def main():
    rclpy.init()
    node = FaceDetectNode()
    #                     ↑因为node_name已经写死，所以这里不需要传入参数
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == '__main__':
    main()    
