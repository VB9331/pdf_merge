# PDF 合并工具

## 简介
本项目基于 MCP 框架，提供 PDF 文件合并服务，可将多个 PDF 文件合并为一个。  
**环境要求：仅支持 Windows 10，禁止 shell 命令和 XML 相关操作。**

## 功能特性
- 支持批量合并 2~20 个 PDF 文件
- 单文件大小不超过 50MB，总文件大小不超过 200MB
- 输出文件名可自定义，未指定时自动生成
- 合并结果保存在当前目录

## 部署步骤

### 1. 克隆项目
```shell
git clone https://your.repo.address/pdf_merge.git
cd pdf_merge
```

### 2. 安装 Python 3.13 及依赖
请确保已安装 Python 3.13 及以上版本。

安装依赖（推荐使用 [uv](https://github.com/astral-sh/uv) 或 pip）：
```shell
pip install uv
```
如使用 `pyproject.toml` 管理依赖，也可直接：
```shell
uv pip install .
# 或
pip install .
```

### 3. 运行服务
```shell
python server.py
```
或通过 MCP CLI 启动：
```shell
mcp run
```

## 使用说明

### 工具调用
通过 MCP 工具或 API 调用 `merge_pdfs`，传入 PDF 文件路径列表和可选输出文件名。

#### 参数说明

- **pdf_files** (必需)：PDF 文件路径列表，2~20 个，文件名以 `.pdf` 结尾
- **output_name** (可选)：输出文件名，支持字母、数字、横线、点、空格，最长 50 字符，未指定时自动生成

#### 响应格式

**成功响应**
```json
{
	"success": true,
	"message": "PDF合并成功",
	"output_file": "输出文件路径",
	"file_size": 文件大小(字节),
	"merged_count": 合并的文件数量
}
```

**错误响应**
```json
{
	"success": false,
	"message": "错误描述信息",
	"error": "具体错误原因"
}
```

### 规则与限制

- 操作系统：仅支持 Windows 10
- 禁止 shell 命令、禁止 XML
- 支持合并 2~20 个 PDF 文件，单文件≤50MB，总文件≤200MB
- 输出文件名支持字母、数字、横线、点、空格，最长 50 字符

详细规则见 [.clinerules/rules.md](.clinerules/rules.md)。

## 常见问题

- 确认所有 PDF 文件路径正确且存在
- 输出文件名如未指定 .pdf 后缀将自动补全
- 如遇权限或依赖问题，请检查 Python 版本及依赖安装情况

## 目录结构

```
pdf_merge/
├── server.py
├── pyproject.toml
├── README.md
├── .clinerules/
│   └── rules.md
└── ...
```

---
