import re
from typing import Dict, List, Optional
from .logger_config import logger

class PlaywrightErrorAnalyzer:
    def __init__(self):
        self.error_patterns = {
            'timeout': r'Timeout \d+ms exceeded',
            'element_not_found': r'Cannot locate element',
            'selector_error': r'selector.*not found',
            'network_error': r'net::ERR_',
            'javascript_error': r'JavaScriptError',
            'frame_error': r'Frame.*not found',
            'wait_error': r'wait.*timeout'
        }

    def analyze_error(self, error_log: str) -> Dict:
        logger.info("开始分析错误日志...")
        
        error_info = {
            'error_type': 'unknown',
            'possible_causes': [],
            'solutions': [],
            'fix_code': '',
            'explanation': ''
        }

        if self._match_pattern('timeout', error_log):
            error_info['error_type'] = 'timeout'
            error_info.update(self._analyze_timeout(error_log))
        elif self._match_pattern('element_not_found', error_log):
            error_info['error_type'] = 'element_not_found'
            error_info.update(self._analyze_element_not_found(error_log))
        elif self._match_pattern('network_error', error_log):
            error_info['error_type'] = 'network_error'
            error_info.update(self._analyze_network_error(error_log))
        else:
            error_info.update(self._analyze_generic_error(error_log))

        logger.info(f"错误分析完成: {error_info['error_type']}")
        return error_info

    def _match_pattern(self, pattern_name: str, text: str) -> bool:
        return bool(re.search(self.error_patterns[pattern_name], text, re.IGNORECASE))

    def _analyze_timeout(self, error_log: str) -> Dict:
        return {
            'possible_causes': [
                '元素加载时间过长',
                '网络连接问题',
                '页面未完全加载',
                '元素被动态生成'
            ],
            'solutions': [
                '增加等待时间',
                '使用显式等待代替固定等待',
                '检查网络连接',
                '确认元素在DOM中存在'
            ],
            'fix_code': '''
# 解决方案1: 使用显式等待
page.wait_for_selector("#submit-btn", timeout=10000)
page.click("#submit-btn")

# 解决方案2: 使用更稳定的定位器
page.get_by_role("button", name="提交").click()

# 解决方案3: 增加超时时间
page.click("#submit-btn", timeout=30000)
''',
            'explanation': '超时错误通常是因为元素未在预期时间内出现。建议使用显式等待或更稳定的定位器。'
        }

    def _analyze_element_not_found(self, error_log: str) -> Dict:
        selector_match = re.search(r'[\'"]([^\'"]+)[\'"]', error_log)
        selector = selector_match.group(1) if selector_match else "未知选择器"

        return {
            'possible_causes': [
                f'选择器 {selector} 不正确',
                '元素在页面加载时不存在',
                '元素在iframe中',
                '元素使用了动态ID',
                '页面结构发生变化'
            ],
            'solutions': [
                '检查选择器是否正确',
                '使用文本定位代替ID定位',
                '检查元素是否在iframe中',
                '使用更稳定的定位策略',
                '添加等待逻辑'
            ],
            'fix_code': f'''
# 解决方案1: 使用文本定位
page.get_by_text("提交").click()

# 解决方案2: 使用角色定位
page.get_by_role("button", name="提交").click()

# 解决方案3: 使用属性定位
page.click("[type='submit']")

# 解决方案4: 使用XPath
page.locator("//button[contains(text(),'提交')]").click()

# 解决方案5: 添加等待
page.wait_for_selector("{selector}", timeout=10000)
page.click("{selector}")
''',
            'explanation': f'找不到元素 {selector}。建议使用更稳定的定位策略，如文本定位或角色定位。'
        }

    def _analyze_network_error(self, error_log: str) -> Dict:
        return {
            'possible_causes': [
                '网络连接问题',
                '服务器无响应',
                '防火墙阻止',
                'DNS解析失败'
            ],
            'solutions': [
                '检查网络连接',
                '检查服务器状态',
                '检查防火墙设置',
                '使用代理'
            ],
            'fix_code': '''
# 解决方案1: 重试机制
max_retries = 3
for i in range(max_retries):
    try:
        page.goto("https://example.com", timeout=30000)
        break
    except Exception as e:
        if i == max_retries - 1:
            raise

# 解决方案2: 增加超时时间
page.goto("https://example.com", timeout=60000)

# 解决方案3: 等待网络空闲
page.wait_for_load_state("networkidle")
''',
            'explanation': '网络错误通常与连接问题相关。建议添加重试机制或检查网络配置。'
        }

    def _analyze_generic_error(self, error_log: str) -> Dict:
        return {
            'possible_causes': [
                '未知错误',
                'Playwright版本问题',
                '浏览器兼容性问题'
            ],
            'solutions': [
                '检查Playwright版本',
                '更新浏览器驱动',
                '查看完整错误日志'
            ],
            'fix_code': '''
# 通用解决方案
try:
    page.click("#submit-btn")
except Exception as e:
    logger.error(f"操作失败: {e}")
    # 添加截图保存
    page.screenshot(path="error.png")
    raise
''',
            'explanation': '遇到未知错误，建议查看完整日志并检查Playwright和浏览器版本。'
        }

def analyze_and_fix(error_log: str, ai_api: Optional[str] = None) -> Dict:
    analyzer = PlaywrightErrorAnalyzer()
    result = analyzer.analyze_error(error_log)
    
    logger.info("=" * 50)
    logger.info("错误分析结果:")
    logger.info(f"错误类型: {result['error_type']}")
    logger.info(f"可能原因: {result['possible_causes']}")
    logger.info(f"解决方案: {result['solutions']}")
    logger.info("=" * 50)
    logger.info("修复代码:")
    logger.info(result['fix_code'])
    logger.info("=" * 50)
    logger.info("详细说明:")
    logger.info(result['explanation'])
    logger.info("=" * 50)
    
    return result

if __name__ == "__main__":
    demo_error = """
Timeout 30000ms exceeded: Cannot locate element with id: submit-btn
=========================Api logging=========================
page.click("#submit-btn")
    """
    
    print("演示模式 - AI错误分析工具")
    print("=" * 60)
    result = analyze_and_fix(demo_error)
    print("\n修复代码:")
    print(result['fix_code'])