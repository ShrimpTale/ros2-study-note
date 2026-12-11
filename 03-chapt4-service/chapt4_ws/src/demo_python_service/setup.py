from setuptools import setup

package_name = 'demo_python_service'

setup(
    name=package_name,
    version='0.0.0',
    packages=[package_name],
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name+"/resource", ['resource/default.jpg']),
        # 实际使用时把待处理的照片放进 resource/，再把文件名加进上面的列表（或直接替换 default.jpg）
        # 下面这行是当时图还没放就登记的写法，recource 拼错且文件不存在，会让 build 失败，先注释掉
        #('share/' + package_name+"/resource", ['resource/default.jpg','recource/test1.jpg']),
        # 头------------↑目标目录------------尾     ↑要额外复制的文件的相对路径
        #作用为在colcon build时将指定的文件复制到指定的目录下
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='root',
    maintainer_email='root@todo.todo',
    description='TODO: Package description',
    license='Apache-2.0',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'learn_face_detect=demo_python_service.learn_face_detect:main',
            'face_detect_node=demo_python_service.face_detect_node:main',
            # <命令名> = <包名>.<模块名>:<函数名>
        ],
    },
)
