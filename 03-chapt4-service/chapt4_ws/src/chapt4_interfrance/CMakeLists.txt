cmake_minimum_required(VERSION 3.8)
project(chapt4_interfrance)

if(CMAKE_COMPILER_IS_GNUCXX OR CMAKE_CXX_COMPILER_ID MATCHES "Clang")
  add_compile_options(-Wall -Wextra -Wpedantic)
endif()

# find dependencies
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

if(BUILD_TESTING)
  find_package(ament_lint_auto REQUIRED)
  # the following line skips the linter which checks for copyrights
  # comment the line when a copyright and license is added to all source files
  set(ament_cmake_copyright_FOUND TRUE)
  # the following line skips cpplint (only works in a git repo)
  # comment the line when this package is in a git repo and when
  # a copyright and license is added to all source files
  set(ament_cmake_cpplint_FOUND TRUE)
  ament_lint_auto_find_test_dependencies()
endif()

ament_package()
