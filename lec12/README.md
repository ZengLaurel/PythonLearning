# Lecture 11: Code Documentation

本目录对应代码文档课堂练习，使用 `prime.py` 完成以下内容：

- 为 `is_prime` 添加 Google 风格的文档字符串，说明功能、参数和返回值。
- 使用 `number: int` 和 `-> bool` 标注参数及返回类型。
- 修正示例逻辑：小于 2 时返回 `False`；检查因子时包含平方根边界。

## 在 PyCharm 中运行

打开 `prime.py`，右键选择运行，或点击文件的运行按钮。
程序会打印若干示例，包括质数、合数、负数、0 和 1。例如：

```text
is_prime(2) = True
is_prime(4) = False
is_prime(9) = False
is_prime(17) = True
```

也可以在本目录的终端中执行：

```powershell
python prime.py
```

## 观察文档和类型提示

1. 在调用位置查看 `is_prime` 的快速文档，观察功能、参数和返回值说明。
2. 输入 `is_prime(`，观察 IDE 提供的参数类型信息。
3. 文件末尾有注释掉的 `is_prime("hello")`。可以暂时取消注释，
   观察 IDE 是否提示字符串与预期的整数类型不符，随后恢复注释。
   提示是否出现取决于 IDE 的类型检查设置。
4. 类型提示不会自动转换或验证参数。错误调用仅用于观察 IDE，
   不应作为正常示例运行。

课件没有说明提交格式和截止日期，具体提交安排以老师或 Moodle 为准。
