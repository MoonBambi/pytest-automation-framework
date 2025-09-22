# 在线考试系统 - Pytest 接口自动化框架

一个简洁而强大的 API 自动化测试框架，基于 **Python + Pytest**，专用于测试 [在线考试系统 (SpringBoot-Vue-OnlineExam)](https://github.com/YXJ2018/SpringBoot-Vue-OnlineExam.git) 的后端接口。

框架实现了 **API 封装**、**数据驱动**、**Fixture 依赖管理** 和 **HTML 报告生成**等核心功能。

## 🛠️ 技术栈

* **Python**
* **Pytest**
* **Requests**
* **PyYAML**
* **pytest-html**

## 🚀 快速开始

**1. 克隆与安装**

```bash
# 克隆项目
git clone [https://github.com/MoonBambi/pytest-automation-framework.git](https://github.com/MoonBambi/pytest-automation-framework.git)
cd pytest-automation-framework

# (可选) 创建并激活虚拟环境
python -m venv venv
source venv/bin/activate # macOS/Linux
.\venv\Scripts\Activate.ps1 # Windows

# 安装依赖
pip install -r requirements.txt
