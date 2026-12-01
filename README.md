# HW2 图像滤波

## 环境
Ubuntu (WSL) 26.04 LTS，Python 3.14.4，独立虚拟环境中安装 opencv-python-headless 5.1.0，已成功导入 cv2。图像实验使用 Windows Python 3.10，OpenCV 5.1.0。

## 文件
- hw2.py：高斯核、滤波和边界填充
- test_hw2.py：和 OpenCV、NumPy 的结果进行数值比较
- results/：运行后得到的三张图
- ubuntu_setup.sh：Ubuntu 配置命令
- sudoku.png：OpenCV 示例图片，来源 https://github.com/opencv/opencv/blob/4.x/samples/data/sudoku.png

## 运行
```bash
pip install numpy opencv-python matplotlib
python hw2.py
python -m unittest test_hw2 -v
```

高斯核参数选择 (3, 0.8)、(5, 1.2)、(9, 2.0)。手写高斯核与库函数的最大绝对误差分别约为 5.55e-17、2.78e-17、6.94e-18。滤波使用滑动窗口逐点乘加，Padding 分别使用补零和边界复制。滤波和填充没有调用 OpenCV 的对应函数。

![核对比](results/kernels.png)
![模糊对比](results/blur.png)
![边界填充对比](results/padding.png)

说明：本次代码及实验整理使用了 AI 辅助，图像与测试结果来自实际程序运行。
