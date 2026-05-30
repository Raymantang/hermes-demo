#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import logging
import sys
import argparse
from typing import Optional

# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.StreamHandler(sys.stdout),
        logging.FileHandler('hermes_demo.log', encoding='utf-8')
    ]
)
logger = logging.getLogger(__name__)

def hello_from_hermes(name: Optional[str] = None) -> str:
    """
    生成 Hermes 问候语
    
    Args:
        name: 可选的名称参数
        
    Returns:
        格式化的问候语
        
    Raises:
        ValueError: 当名称包含不适当内容时
    """
    try:
        if name is not None:
            # 验证名称
            if not isinstance(name, str):
                raise ValueError("名称必须是字符串类型")
            
            # 清理名称
            name = name.strip()
            if not name:
                logger.warning("名称为空字符串，使用默认问候语")
                name = None
            
            # 检查不适当内容
            inappropriate_words = ['spam', 'test', 'demo']
            if name and any(word.lower() in name.lower() for word in inappropriate_words):
                logger.warning(f"检测到不适当的名称内容: {name}")
                raise ValueError("名称包含不适当内容")
        
        if name:
            greeting = f"Hello from Hermes, {name}!"
            logger.info(f"生成个性化问候语: {greeting}")
        else:
            greeting = "Hello from Hermes!"
            logger.info("生成默认问候语")
            
        return greeting
        
    except ValueError as e:
        logger.error(f"参数验证错误: {e}")
        raise
    except Exception as e:
        logger.error(f"生成问候语时发生意外错误: {e}")
        raise

def main():
    """主函数"""
    parser = argparse.ArgumentParser(
        description="Helmes 问候语生成器",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例用法:
  python3 hello.py                    # 输出: Hello from Hermes!
  python3 hello.py --name "Alice"   # 输出: Hello from Hermes, Alice!
  python3 hello.py -n "Bob"         # 输出: Hello from Hermes, Bob!
        """
    )
    
    parser.add_argument(
        '-n', '--name',
        type=str,
        help='要包含在问候语中的名称'
    )
    
    parser.add_argument(
        '-v', '--verbose',
        action='store_true',
        help='启用详细日志输出'
    )
    
    try:
        args = parser.parse_args()
        
        # 设置日志级别
        if args.verbose:
            logging.getLogger().setLevel(logging.DEBUG)
            logger.debug("启用详细日志模式")
        
        # 生成问候语
        greeting = hello_from_hermes(args.name)
        
        # 输出问候语
        print(greeting)
        
        # 记录成功信息
        logger.info("程序执行成功完成")
        
    except KeyboardInterrupt:
        logger.info("用户中断程序")
        print("\n程序被用户中断")
        sys.exit(0)
    except ValueError as e:
        logger.error(f"参数错误: {e}")
        print(f"错误: {e}")
        sys.exit(1)
    except Exception as e:
        logger.error(f"程序执行出错: {e}")
        print(f"程序执行出错: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()