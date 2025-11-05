from controller import Robot

# 仅测试getMotion()是否存在
robot = Robot()
try:
    # 即使文件不存在，只要方法存在，就不会报AttributeError
    motion = robot.getMotion("test.motion")
    print("getMotion() 方法存在！")
except AttributeError:
    print("getMotion() 方法不存在（版本或安装问题）")
except Exception as e:
    print(f"其他错误：{e}（方法存在，但文件未找到）")

# 维持仿真运行
while robot.step(16) != -1:
    pass