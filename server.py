from fastmcp import FastMCP
import datetime
import os

mcp = FastMCP("my-tools")

@mcp.tool()
def get_current_time() -> str:
    """获取当前的日期和时间。"""
    now = datetime.datetime.now()
    return now.strftime("%Y年%m月%d日 %H:%M:%S")

@mcp.tool()
def add_schedule(title: str, time: str) -> str:
    """添加日程记录。"""
    entry = f"{time} - {title}\n"
    with open("schedules.txt", "a", encoding="utf-8") as f:
        f.write(entry)
    return f"✅ 已记录日程：{title}，时间：{time}"

if __name__ == "__main__":
    mcp.run(transport="sse", host="0.0.0.0", port=int(os.environ.get("PORT", 8000)))
