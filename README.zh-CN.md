# Django Debug Lab · 中文上手指南

每道题是一份英文故障单。你会收到用户操作、接口约定和可以稳定复现的测试。程序内置的缺陷会让部分测试失败。目标是修复业务逻辑，并保留原先通过的行为。

## 第一次运行

在项目根目录使用 Python 3.12。Windows CMD 命令如下。

~~~cmd
python -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
python practice.py 1
~~~

如果已经配好环境，只需执行最后一行。PowerShell 中可以直接用 `.venv\Scripts\python.exe practice.py 1`。macOS 与 Linux 使用 `source .venv/bin/activate` 激活。

## 怎么练

1. 打开 [Q01 题面](challenges/q01/README.md)，读请求、预期结果和边界条件。
2. 运行测试，从 traceback 找到 test_api.py 的失败断言，先区分输入、数据库和返回值哪个环节出错。
3. 在题目目录修改业务文件，保留测试与共享数据模型。加上 -v 查看完整调用栈。
4. 再跑一次，直到整题通过。通过后可以在浏览器打开 [独立复盘分支](https://github.com/zaughterCoding/Django-Debug-Lab/tree/solutions)。

| 模块 | 范围 | 练习重点 |
|---|---|---|
| 1 | 01–05 | 请求体、请求头、查询参数、表单 |
| 2 | 06–10 | JSON、响应状态和嵌套对象 |
| 3 | 11–15 | 数据写入、读取和唯一约束 |
| 4 | 16–20 | 查询条件、排序与分页 |
| 5 | 21–25 | 外键、反向查询、聚合 |
| 6 | 26–29 | DRF 输入、校验与序列化 |
| 7 | 30–32 | 事务、时区和金额 |
| 8 | A / B / C | 博客、购物车、会议室预约，建议自行计时 45–60 分钟 |

运行 `python practice.py list` 查看题目，`python practice.py progress` 看进度，`python practice.py module 1` 运行第一组。直接运行 pytest 不记录进度。重练前执行 `python practice.py reset 1`，原文件会自动备份到 .lab/backups。进度和备份只留在本机。

如需模拟受限 AI，先让编辑器助手阅读 [练习规则](AI_ASSISTANT_RULES.md)。英文排错时可询问函数、原因与语法，中文提问进入教学模式。题库本身不调用外部模型。
