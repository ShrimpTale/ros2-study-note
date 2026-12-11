# 自用ROS2 Humble复习笔记，所有内容为ai协助整理

其实这些完全可以放在本地的，但是我寻思这里太空了要放点什么

因为记得确实详细所以也许有某些参考价值（？）

复习入口：[`REVIEW.md`](REVIEW.md)

笔记基于 B站鱼香ROS机器人 《ROS 2机器人开发从入门到实践》

下面都是ai实时更新的概览

## 环境

| 项 | 版本 |
| --- | --- |
| OS | Ubuntu 22.04 |
| ROS 2 | Humble |
| Python | 3.10 |
| 构建 | colcon（`ament_python` 包） |

## 目录结构

```text
.
├── REVIEW.md                          # 复习路线：按课程编号排
├── 01-chapt2-节点基础/                 # 第 2 章（2.1.1–2.5.3.1）
│   ├── README.md                     # 本章说明 + 踩过的坑
│   ├── ros2_python_node.py           # 最早的散装练习（带 __main__）
│   └── chapt2_ws/src/demo_python_pkg/
│       ├── README.md                 # 本包内阅读顺序
│       ├── demo_python_pkg/          # python_node / person_node / writer_node / learn_thread
│       ├── package.xml
│       ├── setup.py                  # entry_points 在这里
│       └── test/                     # ament 模板自带的三件套
├── 02-chapt3-话题/                    # 第 3 章（3.2.1 / 3.2.2）
│   ├── README.md
│   ├── muban.py                      # 话题节点模板
│   └── topic_ws/src/demo_python_topic/
│       ├── README.md                 # 本包内阅读顺序
│       ├── demo_python_topic/        # novel_pub_node / novel_sub_node
│       ├── package.xml
│       └── setup.py
└── 03-chapt4-service/                    # 第 4 章（4.2.1–4.2.4 / 4.4.1）
    └── chapt4_ws/src/
        ├── chapt4_interfrance/          # 服务接口包（ament_cmake）
        │   ├── srv/FaceDetector.srv     # 请求 Image，返回数量/耗时/四个边界数组
        │   ├── CMakeLists.txt           # rosidl_generate_interfaces
        │   └── package.xml
        └── demo_python_service/         # 人脸检测（ament_python）
            ├── demo_python_service/learn_face_detect.py
            ├── demo_python_service/face_detect_node.py   # 4.2.3 服务端
            ├── demo_python_service/face_detect_client_node.py   # 4.2.4 客户端
            ├── resource/default.jpg     # 待检测的图，setup.py 的 data_files 拷进 share
            ├── setup.py                 # console_scripts + data_files
            └── package.xml
```

## License

各功能包内保留 ROS 2 包模板自带的 Apache-2.0 `LICENSE`。
