import espeaking
import rclpy
import requests
from rclpy.node import Node
from example_interfaces.msg import String

from queue import Queue
#和发布端用同一种消息类型，话题才对得上

import threading
#为读小说单开一个线程，与主线程的下载不冲突

import time
#用于休眠功能

class NovelSubNode(Node):
    def __init__(self,node_name):
        super().__init__(node_name)
        self.get_logger().info(f'{node_name}启动')
        self.novel_subscriber=self.create_subscription(String,'novel',self.novel_callback,10)
        #创建订阅者并保存到类的属性中，回调函数是novel_callback
        
        self.novel_queue=Queue()
        #创建队列,用来存放订阅到的小说内容

        self.speech_thread=threading.Thread(target=self.speech_thread)
        #开一个线程给读小说功能                   ↑目标函数      ↑是speech_thread函数
        self.speech_thread.start()
        #线程不会自己启动，需要调用start()方法手动开启

    def novel_callback(self,msg):
        self.novel_queue.put(msg.data)
        #将订阅到的小说内容放入队列中

    def speech_thread(self):
        #函数作用：不断从队列中取出小说内容并调用espeaking库进行朗读
        
        speaker=espeaking.Speaker()
        speaker.voice='zh'
        #设置声音语言

        while rclpy.ok():
        #ok意为当ROS2正常运行（未退出）时，保持循环
            if self.novel_queue.qsize()>0:
                text=self.novel_queue.get()
                #设一个变量text来存放从队列中取出的小说内容
                self.get_logger().info(f'朗读小说内容：{text}')
                
                speaker.say(text)#说
                speaker.wait_done()#等说完 
            else:
                rclpy.sleep(1)
                #如果队列中没有小说内容，就休眠1秒，避免CPU占用过高
            

def main():
    rclpy.init()
    node =NovelSubNode('novel_sub')
    rclpy.spin(node)
    rclpy.shutdown()