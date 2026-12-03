# research-tools-week1

本仓库用于完成数据安全和隐私保护实验一中的 Git、Codex 与基础编程任务。

## 项目结构

```text
research-tools-week1/
├── code/
│   ├── file_sha256.py
│   └── test_file_sha256.py
├── result/
│   └── sha256_result.txt
├── report/
│   └── 24347070陆泳茵实验一.pdf
├── test.txt
└── README.md
```

## 运行方法

在仓库根目录执行：

```powershell
python code\file_sha256.py test.txt
```

预期输出：

```text
文件 test.txt 的SHA256：30fb73663f792d035b6c4707cc84032eb63fcbeb5d27361c5d2f6785b8b3f35e
```

## 测试

在仓库根目录执行：

```powershell
$env:PYTHONPATH = "code"
python -m unittest discover -s code -p "test_*.py"
```

脚本以二进制模式分块读取文件，因此可以处理文本、图片和其他类型的文件。测试覆盖正常文件、缺失路径和目录路径三种情况。

## Git 工作流

本实验使用以下流程记录和发布修改：

```powershell
git status
git diff
git add <files>
git commit -m "<description>"
git push
```

提交前先检查差异，避免把密钥、临时文件或无关修改加入仓库。
