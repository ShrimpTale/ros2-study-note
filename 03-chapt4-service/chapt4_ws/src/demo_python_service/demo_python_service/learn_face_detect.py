import face_recognition
#python的人脸识别库
import cv2
#opencv，视觉库
from ament_index_python.packages import get_package_share_directory
#        获取colcon build后这个功能包share目录的绝对路径↑
import os
#这里用于拼接路径防止报错

def main():
    #default_image_path = get_package_share_directory('demo_python_service') + '/resource/default.jpg'
    # 获取图片的绝对路径
    #       ↓
    default_image_path = os.path.join(get_package_share_directory('demo_python_service'), 'resource/default.jpg')
    # 通过os.path.join()方法拼接路径，防止报错sszx

    image = cv2.imread(default_image_path)
    #用cv2读取图片，得到图像数据，包含图像的像素信息，图像的宽高等信息

    face_locations = face_recognition.face_locations(image, number_of_times_to_upsample=1, model="hog")
    #                                                 ↑图片             ↑识别脸大小             ↑识别模型  
    #调用face_recognition库的face_locations方法，并把人脸位置存为变量

    for top, right, bottom, left in face_locations:
        #对这四个参数：
        cv2.rectangle(image, (left, top), (right, bottom), (255, 0, 0), 2)
        #给人脸画框

    cv2.imshow('Face_Detecte_Result', image)
    #显示图片
    cv2.waitKey(0)
    #按任意键退出

if __name__ == '__main__':
    main()

#记得改setup与package.xml文件


  