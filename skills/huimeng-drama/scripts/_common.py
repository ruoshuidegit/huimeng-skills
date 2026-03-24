"""绘梦 AI Skills 公共模块 — 认证、HTTP 请求封装

仅使用 Python 标准库，无需安装额外依赖。
"""
import os
import sys
import json
import urllib.request
import urllib.error
import urllib.parse
import time

# ==================== 配置 ====================
API_BASE = os.environ.get("HUIMENG_API_BASE", "https://api.huimengai.com")
API_KEY = os.environ.get("HUIMENG_API_KEY", "")


def get_headers(content_type="application/json"):
    """获取请求头，含认证信息"""
    if not API_KEY:
        output_error("HUIMENG_API_KEY 环境变量未设置，请先设置 API 密钥")
        sys.exit(1)
    headers = {"Authorization": f"Bearer {API_KEY}"}
    if content_type:
        headers["Content-Type"] = content_type
    return headers


def api_request(method, path, data=None, params=None):
    """发送 API 请求并返回 JSON 响应"""
    url = f"{API_BASE}{path}"
    if params:
        url += "?" + urllib.parse.urlencode(params)
    headers = get_headers()
    body = json.dumps(data).encode("utf-8") if data else None

    req = urllib.request.Request(url, data=body, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=300) as resp:
            resp_body = resp.read().decode("utf-8")
            if resp_body:
                return json.loads(resp_body)
            return {"status": "ok"}
    except urllib.error.HTTPError as e:
        error_body = e.read().decode("utf-8")
        try:
            error_json = json.loads(error_body)
        except (json.JSONDecodeError, ValueError):
            error_json = {"detail": error_body}
        output_error(f"API 请求失败 (HTTP {e.code})", error_json)
        sys.exit(1)
    except urllib.error.URLError as e:
        output_error(f"网络连接失败: {e.reason}")
        sys.exit(1)


def upload_file(path, file_path):
    """上传文件（multipart/form-data）"""
    import mimetypes
    boundary = f"----HuimengBoundary{int(time.time() * 1000)}"
    filename = os.path.basename(file_path)
    content_type, _ = mimetypes.guess_type(file_path)
    content_type = content_type or "application/octet-stream"

    with open(file_path, "rb") as f:
        file_data = f.read()

    body = (
        f"--{boundary}\r\n"
        f'Content-Disposition: form-data; name="file"; filename="{filename}"\r\n'
        f"Content-Type: {content_type}\r\n\r\n"
    ).encode("utf-8") + file_data + f"\r\n--{boundary}--\r\n".encode("utf-8")

    url = f"{API_BASE}{path}"
    headers = get_headers(content_type=None)
    headers["Content-Type"] = f"multipart/form-data; boundary={boundary}"

    req = urllib.request.Request(url, data=body, headers=headers, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=120) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        error_body = e.read().decode("utf-8")
        try:
            error_json = json.loads(error_body)
        except (json.JSONDecodeError, ValueError):
            error_json = {"detail": error_body}
        output_error(f"文件上传失败 (HTTP {e.code})", error_json)
        sys.exit(1)


def poll_task(task_id, interval=3, max_wait=600):
    """轮询任务状态直到完成或超时"""
    elapsed = 0
    while elapsed < max_wait:
        result = api_request("GET", f"/api/v1/open/generate/query/{task_id}")
        status = result.get("status", "unknown")
        if status in ("completed", "success", "done"):
            return result
        if status in ("failed", "error", "cancelled"):
            output_error(f"任务失败: {result.get('error', '未知错误')}")
            sys.exit(1)
        time.sleep(interval)
        elapsed += interval
    output_error(f"任务超时（已等待 {max_wait} 秒）")
    sys.exit(1)


def download_file(url, output_path):
    """下载文件到本地"""
    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
    req = urllib.request.Request(url)
    with urllib.request.urlopen(req, timeout=120) as resp:
        with open(output_path, "wb") as f:
            f.write(resp.read())
    return output_path


def output(data):
    """输出 JSON 结果"""
    print(json.dumps(data, ensure_ascii=False, indent=2))


def output_error(message, details=None):
    """输出错误信息"""
    error = {"error": message}
    if details:
        error["details"] = details
    print(json.dumps(error, ensure_ascii=False, indent=2), file=sys.stderr)
