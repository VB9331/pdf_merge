from mcp.server.fastmcp import FastMCP
from PyPDF2 import PdfMerger
import os
from typing import List, Dict
import uuid

# 创建MCP服务器实例
mcp = FastMCP("合并pdf")

@mcp.tool()
async def merge_pdfs(pdf_files: List[str], output_name: str = None) -> Dict:
    """
    合并多个PDF文件
    :param pdf_files: PDF文件路径列表
    :param output_name: 输出文件名(可选)
    :return: 包含合并结果的字典
    """
    # 生成输出文件名
    if not output_name:
        output_name = f"merged_{str(uuid.uuid4())[:8]}.pdf"
    elif not output_name.lower().endswith('.pdf'):
        output_name += '.pdf'

    try:
        # 检查所有PDF文件是否存在
        for pdf_file in pdf_files:
            if not os.path.exists(pdf_file):
                return {
                    "success": False,
                    "message": f"PDF文件不存在: {pdf_file}",
                    "error": "文件未找到"
                }

        # 创建PDF合并器
        merger = PdfMerger()

        # 添加所有PDF文件
        for pdf_file in pdf_files:
            merger.append(pdf_file)

        # 保存合并后的文件
        merger.write(output_name)
        merger.close()

        # 获取输出文件的大小
        output_size = os.path.getsize(output_name)

        return {
            "success": True,
            "message": "PDF合并成功",
            "output_file": output_name,
            "file_size": output_size,
            "merged_count": len(pdf_files)
        }

    except Exception as e:
        return {
            "success": False,
            "message": "PDF合并过程发生错误",
            "error": str(e)
        }

if __name__ == "__main__":
    mcp.run(transport="stdio")