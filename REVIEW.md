# 复习路线

按课程分两章：第二章节点、第三章话题。每节只看一个文件：先读注释，再对着代码看一遍，最后回答文末的自测题。
标题链接直接跳到 GitHub 上对应的行，不用在目录里翻。

预计用时：40 分钟（第二章约 25 分钟，第三章约 15 分钟）。

目录前的 `01-` / `02-` 只用来排序，包内文件名没动（ROS 导入依赖原名）；点标题会跳到 GitHub 对应的行。

---

## 第二章 节点

### 2.1.1 · 一个节点最小能有多小

[`01-chapt2-节点基础/ros2_python_node.py` L7–L21](01-chapt2-节点基础/ros2_python_node.py#L7-L21) · 21 行 · 2026-10-20

**目标**：记住 `init → Node → spin → shutdown` 这个顺序。

要点：

- `rclpy.init()` 初始化上下文、分配资源；`rclpy.shutdown()` 收尾。
- `Node('python_node')` 是**手动**创建的，ROS 2 里没有 ROS 1 那种隐式节点；`python_node` 就是 `ros2 node list` 里看到的名字。
- `rclpy.spin(node)` 是阻塞循环，一直转，直到 Ctrl-C 才返回——所以它后面的 `shutdown()` 是"退出时才执行"。

自测：为什么 `spin(node)` 之后的代码在运行时看起来"没执行"？

---

### 2.2 · 把节点搬进功能包

[`.../demo_python_pkg/python_node.py` L7–L19](01-chapt2-节点基础/chapt2_ws/src/demo_python_pkg/demo_python_pkg/python_node.py#L7-L19) · 22 行 · 2026-10-22

配套看：[`setup.py` L21–L29](01-chapt2-节点基础/chapt2_ws/src/demo_python_pkg/setup.py#L21-L29)（`entry_points` 那段）

**目标**：搞清楚 `ros2 run` 到底跑了哪个函数。

要点：

- 这个文件里没有 `if __name__ == '__main__'`——入口不在这里，在 `setup.py`：
  `'python_node = demo_python_pkg.python_node:main'` 意思是"可执行名 = 包.模块:函数"。
- `ros2 run demo_python_pkg python_node` → 实际执行 `demo_python_pkg/python_node.py` 里的 `main()`。
- 注释里那句"记得结尾加逗号"是踩过坑的：两条 entry 之间漏逗号，Python 会把两个字符串**隐式拼接**，装出一个畸形脚本（`...mainexe`）。

自测：如果 `main` 改名成 `run`，要改哪一行？

---

### 2.5.1 · 写一个自定义节点类

[`.../person_node.py` L8–L26](01-chapt2-节点基础/chapt2_ws/src/demo_python_pkg/demo_python_pkg/person_node.py#L8-L26) · 40 行 · 2026-10-22（10-26 补的注释）

**目标**：`class XxxNode(Node)` 的骨架。

要点：

- `__init__` 里第一件事是 `super().__init__(node_name)`：父类负责把节点注册进 ROS，不调它，后面 `create_publisher` 之类全用不了。
- 参数带类型注解：`(self, node_name: str, name_value: str, age_value: int) -> None`，`-> None` 表示不返回值。
- 自己的属性 `self.name` / `self.age` 在 `__init__` 里建；方法（`eat`）里用 `self.get_logger().info()` 打日志，会带节点名。

自测：`self.name` 和局部变量 `name` 有什么区别？为什么函数外不能 `self.name = ...`？

---

### 2.5.1 · 再继承一层

[`.../writer_node.py` L5–L10](01-chapt2-节点基础/chapt2_ws/src/demo_python_pkg/demo_python_pkg/writer_node.py#L5-L10) · 24 行 · 2026-10-22

**目标**：子类怎么把父类的参数接过来。

要点：

- `WriterNode(PersonNode)`：父类已经是 `Node` 的子类，所以这里**不用再** `from rclpy.node import Node`。
- `super().__init__(node_name, name, age)` 必须按父类的参数顺序传，传完再写自己的 `self.book = book`。
- `main()` 里 `destroy_node()` 返还资源，再 `shutdown()`。

自测：`WriterNode('sb','sb',91,'shu')` 四个参数分别落到父类和子类的哪个属性上？

---

### 2.5.3.1 · 线程：为什么不能直接调下载

[`.../learn_thread.py` L15–L24](01-chapt2-节点基础/chapt2_ws/src/demo_python_pkg/demo_python_pkg/learn_thread.py#L15-L24) · 37 行 · 2026-10-26

**目标**：`threading.Thread(target=..., args=...)` 两个参数。

要点：

- `target` 是要执行的函数，`args` 是传给它的参数元组——注释里用两个箭头标出来了。
- 如果在 `start_download` 里直接 `self.download(...)`，三个下载会串行，一个卡住全卡住；`Thread(...).start()` 才是并发。
- `requests.get()` 返回 `Response` 对象，`.text` 是它的**属性**（不是 `requests` 的方法）；`encoding='utf-8'` 决定怎么解码。

自测：`thread.start()` 之后 `start_download` 会等下载完吗？打印出来的线程号为什么不同？

---

## 第三章 话题

### 模板 · 话题节点模板（不在课程里）

[`02-chapt3-话题/muban.py` L4–L13](02-chapt3-话题/muban.py#L4-L13) · 13 行 · 2026-10-26

**目标**：开新话题节点时复制它。

要点：

- 骨架只有 `class XxxNode(Node)` + `__init__` + `main`，没有发布也没有订阅。
- 复制后改三处：类名、`main()` 里的节点名、`super().__init__(node_name)` 之前的参数。

自测：要在这个模板上加一个发布者，最少加几行？加在哪？

---

### 3.2.1 · 发布者：队列 + 定时器

[`.../novel_pub_node.py` L9–L45](02-chapt3-话题/topic_ws/src/demo_python_topic/demo_python_topic/novel_pub_node.py#L9-L45) · 62 行 · 2026-10-29

**目标**：`create_publisher` / `create_timer` 的参数，以及"先入队、定时再发"的套路。

要点：

- `self.create_publisher(String, 'novel', 10)`：消息类型、话题名、**缓存大小**（不是队列长度）。
- `self.create_timer(5, self.timer_callback)`：间隔秒数、回调函数。
- `download()` 里 `requests.get` → `encoding='utf-8'` → `text.splitlines()` 按行切 → 每行 `put` 进 `Queue`；`timer_callback` 每次取一行，包成 `String()`，赋给 `msg.data` 再 `publish`。
- `splitlines()` 是普通字符串方法，跟 ROS 消息无关——注释里专门标了"不是 ros 的消息类型"。

自测：为什么队列要在 `create_timer` **之前**建？

---

### 3.2.2 · 订阅者：收进队列，另开线程朗读

[`.../novel_sub_node.py` L16–L54](02-chapt3-话题/topic_ws/src/demo_python_topic/demo_python_topic/novel_sub_node.py#L16-L54) · 60 行 · 2026-11-29

**目标**：订阅 `novel` 话题，把收到的每一行放进队列；另一个线程不停取出来，交给 espeak 朗读。

要点：

- `self.create_subscription(String, 'novel', self.novel_callback, 10)`：消息类型、话题名、回调、缓存。回调必须写成 `self.novel_callback`，裸写 `novel_callback` 就是未定义的名字。
- 回调只做入队：`self.novel_queue.put(msg.data)`。`msg` 是消息对象，内容在 `msg.data`；回调跑在 executor 里，不能在里面干慢活。
- 朗读单独开线程：`threading.Thread(target=self.speech_thread).start()`，循环 `while rclpy.ok()`：取队列 → `speaker.say()` → `speaker.wait_done()`；队列空时 `sleep(1)`，避免空转吃满 CPU。
- 三处跑之前要改：`import espeaking` 应为 `espeakng`；空队列里的 `rclpy.sleep(1)` 应为 `time.sleep(1)`（`rclpy` 没有 `sleep`）；文件末尾没有 `if __name__ == '__main__': main()`，`setup.py` 也还没注册这个节点，所以现在 `ros2 run` 起不来。

自测：朗读为什么必须单开线程？直接写在 `novel_callback` 里会怎样？

---

### 3.3.2 · 订阅 pose 实现闭环控制

**目标**：订阅 `/turtle1/pose` 拿海龟的位置和朝向，再把 `/turtle1/cmd_vel` 发回去，用反馈修正轨迹——和 3.3.1 的"开环发固定速度"对照。

要点：

- `turtlesim/msg/Pose` 带 `x` / `y` / `theta` / `linear_velocity` / `angular_velocity`；`geometry_msgs/msg/Twist` 平面运动只用 `linear.x` 和 `angular.z`。
- 一收一发：`create_subscription(Pose, '/turtle1/pose', self.pose_callback, 10)` + `create_publisher(Twist, '/turtle1/cmd_vel', 10)`。
- 闭环的核心是把"想要的"减"现在的"当误差：误差大就多转、误差小就少转，接近 0 就直走；3.3.1 是写死角速度，走成什么样取决于起点。
- 角度差要归一化到 [-π, π]，否则从 179° 转到 -179° 会绕一大圈。

自测：为什么角速度要用 `pose.theta` 的误差算，而不是像 3.3.1 那样写死一个常数？

---

## 第四章 服务

### 4.2.1 · 自定义服务接口

[`.../chapt4_interfrance/srv/FaceDetector.srv` L1–L18](03-chapt4-service/chapt4_ws/src/chapt4_interfrance/srv/FaceDetector.srv#L1-L18) · 18 行 · 2026-12-03

**目标**：用 `.srv` 定义"人脸识别"服务：客户端发一张图，服务端回人脸数量、耗时和四个边界数组。

要点：

- `.srv` 是"请求 + `---` + 响应"：`---` 上面是客户端发过去的，下面是服务端返回的；`.msg` 只有单向数据，没有这两段。
- 请求可以直接用别的包的消息类型：`sensor_msgs/Image image`；响应里 `int32[] top` 这种是数组，`number` 当时拼成过 `numbeer`（2026-12-08 改正，服务端/客户端都按 `number` 写）。
- 包名 `chapt4_interfrance` 是 interface 的拼写错误；`project()`、`<name>`、`rosidl_generate_interfaces()` 三处同名，别只改一处。

配套文件（注释原样）：

[`CMakeLists.txt` L9–L22](03-chapt4-service/chapt4_ws/src/chapt4_interfrance/CMakeLists.txt#L9-L22)

```cmake
find_package(ament_cmake REQUIRED)
#后两个是自己添加的依赖
find_package(sensor_msgs REQUIRED)
find_package(rosidl_default_generators REQUIRED)
#cmake函数，来自依赖rosidl_default_generators
#用于转化msg等消息接口定义文件为可执行代码、

rosidl_generate_interfaces(${PROJECT_NAME}
  "srv/FaceDetector.srv"
  #消息接口文件相对路径，可以添加多个
  DEPENDENCIES sensor_msgs #加依赖的消息接口文件
)

#需在package.xml中声明<member_of_group>rosidl_interface_packages</member_of_group>
```

[`package.xml` L10–L15](03-chapt4-service/chapt4_ws/src/chapt4_interfrance/package.xml#L10-L15)

```xml
  <buildtool_depend>ament_cmake</buildtool_depend>

  <member_of_group>rosidl_interface_packages</member_of_group>

  <depend>sensor_msgs</depend>
  <depend>rosidl_default_generators</depend>
```

自测：`.srv` 里用了 `sensor_msgs/Image`，但 `package.xml` 忘了写 `<depend>sensor_msgs</depend>`，会在哪一步出问题？

---

### 4.2.2 · 人脸检测

[`.../demo_python_service/demo_python_service/learn_face_detect.py` L1–L37](03-chapt4-service/chapt4_ws/src/demo_python_service/demo_python_service/learn_face_detect.py#L1-L37) · 40 行 · 2026-12-03

**目标**：读 `resource/default.jpg`，用 `face_recognition` 找出人脸坐标，再用 OpenCV 画框显示。

要点：

- 图片路径不能写死：`get_package_share_directory('demo_python_service')` 取 install 后这个包的 share 目录，再 `os.path.join(..., 'resource/default.jpg')`；那个 jpg 是 `setup.py` 的 `data_files` 在 build 时拷进去的，不写那行运行时找不到图。
- `face_recognition.face_locations(image, number_of_times_to_upsample=1, model="hog")` 返回 `(top, right, bottom, left)` 四元组列表；`hog` 是 CPU 模型，`cnn` 要 GPU。
- 画框 `cv2.rectangle(image, (left, top), (right, bottom), (255,0,0), 2)`：OpenCV 坐标是 `(x, y)`，所以 left/right 在前、top/bottom 在后，跟 `face_locations` 的元组顺序不一样。
- `cv2.imshow` + `cv2.waitKey(0)` 要图形界面；容器里没有 X，跑不出来（得在带桌面的环境跑）。
- 依赖写的是 `chapt4_interfrance`（原来误写成 `chapt4_interfaces`，2026-12-04 改正）——名字必须和接口包的 `<name>` 一致，否则 rosdep/依赖检查找不到。

配套文件（注释原样）：

[`setup.py` L9–L16](03-chapt4-service/chapt4_ws/src/demo_python_service/setup.py#L9-L16)

```python
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name+"/resource", ['resource/default.jpg','recource/test1.jpg']),
        # 头------------↑目标目录------------尾     ↑要额外复制的文件的相对路径
        #作用为在colcon build时将指定的文件复制到指定的目录下
    ],
```

[`package.xml` L10–L11](03-chapt4-service/chapt4_ws/src/demo_python_service/package.xml#L10-L11)

```xml
  <depend>rclpy</depend>
  <depend>chapt4_interfrance</depend>
```

自测：`data_files` 里 `('share/' + package_name + "/resource", ['resource/default.jpg'])` 这行删掉，运行 `ros2 run demo_python_service learn_face_detect` 会在哪一步失败？

---

### 4.2.3 · 人脸检测服务实现

[`.../demo_python_service/demo_python_service/face_detect_node.py` L1–L89](03-chapt4-service/chapt4_ws/src/demo_python_service/demo_python_service/face_detect_node.py#L1-L89) · 89 行 · 2026-12-11

**目标**：把 4.2.2 的检测逻辑包成服务端——客户端发图就检测，没发就用默认图，返回人脸数量、耗时和四个坐标数组。

要点：

- `create_service(FaceDetector, 'face_detect', self.detect_face_callback)`：类型 / 服务名 / 回调；服务名要和客户端一致。
- 回调签名 `(self, request, response)`：`request.image` 是 `sensor_msgs/Image`，用 `self.bridge.imgmsg_to_cv2(request.image, desired_encoding='bgr8')` 转成 OpenCV 数组。
- 判空用字段：`if request.image.height != 0 and request.image.width != 0`。消息对象本身永远为真，`request.image != 0` 测的是"它是不是整数 0"，恒为真。
- `shibie()` 只接收数组、返回 `face_locations`；`cv2.imread` 只在"没传图"的分支里用。
- 响应要填全：`number`、`use_time`（服务端计时）、`top/right/bottom/left`；最后 `return response`。
- 四个数组从 `face_locations` 拆出来：`response.top = [l[0] for l in face_locations]`，`right/bottom/left` 同理，长度和 `number` 一致。
- 服务端不画框：`shibie()` 只返回坐标，画框交给客户端（响应里没有图片字段，画了也没人看）。
- 这两个识别参数后来改成了 ROS 2 参数（可在运行时改），见 4.4.1。

配套文件（注释原样）：

[`setup.py` L24–L30](03-chapt4-service/chapt4_ws/src/demo_python_service/setup.py#L24-L30)

```python
    entry_points={
        'console_scripts': [
            'learn_face_detect=demo_python_service.learn_face_detect:main',
            'face_detect_node=demo_python_service.face_detect_node:main',
            # <命令名> = <包名>.<模块名>:<函数名>
        ],
    },
```

自测：回调里为什么不能用 `if request.image:` 判断有没有图？

---

### 4.2.4 · 人脸检测客户端

[`.../demo_python_service/demo_python_service/face_detect_client_node.py` L1–L75](03-chapt4-service/chapt4_ws/src/demo_python_service/demo_python_service/face_detect_client_node.py#L1-L75) · 75 行 · 2026-12-11

**目标**：客户端读一张图，转成 `sensor_msgs/Image` 发给 `face_detect` 服务，拿回数量/耗时/四个数组，再在本地画框显示。

要点：

- `create_client(FaceDetector, 'face_detect')`：类型 + 服务名，名字必须和服务端 `create_service` 里的完全一致。
- 发之前先等：`while not self.client.wait_for_service(timeout_sec=1.0)`；不写的话服务端没起来时请求会直接失败。
- `request.image = self.bridge.cv2_to_imgmsg(self.image, encoding='bgr8')`：本地 numpy 图 → ROS `Image`，和服务端 `imgmsg_to_cv2` 是反过程。
- `call_async` 返回 `future`；`rclpy.spin_until_future_complete(self, future)` 等结果，`future.result()` 拿 `response`。
- 画框顺序是 `(left, top)`、`(right, bottom)`，和 `face_locations` 的 `(top, right, bottom, left)` 顺序不一样，别照抄。
- 客户端还没注册进 `setup.py`，现在靠文件末尾的 `if __name__ == '__main__': main()`，直接 `python3 face_detect_client_node.py` 跑。
- `cv2.imshow` 要图形界面；容器里没有，跑之前把 `show_response` 末尾那两句注释掉，或到带桌面的环境跑。
- `send_request(self, image)` 的 `image` 形参实际没用到（函数里用的是 `self.image`），`main` 里传 `node.image` 只是凑参数。

自测：去掉 `wait_for_service` 会怎样？`spin_until_future_complete` 又解决了什么问题？

---

### 4.4.1 · 参数声明与设置

[`.../face_detect_node.py` L27–L38](03-chapt4-service/chapt4_ws/src/demo_python_service/demo_python_service/face_detect_node.py#L27-L38) · 89 行 · 2026-12-11

**目标**：把原来写死的两个识别参数改成 ROS 2 参数——运行时能改、启动时能传，不用改代码重编。

要点：

- `declare_parameter('名字', 默认值)` 声明参数并给默认值；`get_parameter('名字').value` 取出当前值存到 `self.xxx`，`shibie()` 里的用法一行没改。
- 运行时改：`ros2 param set /face_detect_node model cnn`（节点在跑才生效）。
- 启动时传：`ros2 run demo_python_service face_detect_node --ros-args -p model:=cnn -p number_of_times_to_upsample:=2`。
- 参数是**节点级**的，`ros2 param list` 能列出来；这里声明的两个在服务端节点 `face_detect_node` 名下。

**和上一课的关系**：4.2.3 里这两行是普通属性、值写死在 `__init__`：

```python
self.number_of_times_to_upsample = 1
self.model = "hog"
```

想换模型只能改源码再 `colcon build`。这一课把"值从代码里写死"换成"值从参数服务器来"：属性还在、`shibie()` 不动，但 `model` 可以运行时 `ros2 param set`，也可以在启动命令里用 `-p` 指定。换句话说，4.2.3 解决"服务能不能跑"，4.4.1 解决"参数能不能不重编就改"。

配套（注释原样）：

```python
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
```

自测：`declare_parameter` 已经给了默认值，为什么还要 `get_parameter(...).value` 再赋给 `self.xxx` 一次？
