# Python基础语法学习笔记（Python3.x适配版）
## 核心内容
1. **循环语法**：while/for循环的基础使用，小括号对判断条件无功能影响
2. **字符串引号**：单/双引号包裹字符串完全等效，嵌套时按需选择
3. **自定义函数**：
   - 无返回值函数：默认返回`None`，即使赋值给变量也仅得到`None`
   - 有返回值函数：通过`return`关键字返回有效结果
4. **Numpy基础**：`np.arange(x)`生成0到x-1的整数序列，用于循环次数控制

## 运行环境
- Python版本：3.7+
- 依赖库：numpy（安装命令：`pip install numpy`）

## 运行方式
1. 直接运行：`python python_basic_learning.py`
2. Jupyter运行：复制代码到Jupyter单元格逐段执行

## 关键差异（Python2.7 vs Python3.x）
- Python3中`print`必须加括号
- 无返回值函数默认返回`None`（跨版本一致）
- Numpy库仅支持Python3.0+（2019年后停止Python2支持）