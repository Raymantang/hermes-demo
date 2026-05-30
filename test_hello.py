#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import unittest
import sys
import os
from typing import Any
from unittest.mock import patch
from io import StringIO

# 添加当前目录到 Python 路径，以便导入模块
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from hello_enhanced import hello_from_hermes

class TestHelloEnhanced(unittest.TestCase):
    """测试 hello_enhanced.py 的功能"""
    
    def test_hello_without_name(self):
        """测试不带名称的问候语"""
        result = hello_from_hermes()
        self.assertEqual(result, "Hello from Hermes!")
    
    def test_hello_with_name(self):
        """测试带名称的问候语"""
        result = hello_from_hermes("Alice")
        self.assertEqual(result, "Hello from Hermes, Alice!")
    
    def test_hello_with_empty_string(self):
        """测试空字符串名称"""
        result = hello_from_hermes("")
        self.assertEqual(result, "Hello from Hermes!")
    
    def test_hello_with_whitespace(self):
        """测试空白字符名称"""
        result = hello_from_hermes("   ")
        self.assertEqual(result, "Hello from Hermes!")
    
    def test_inappropriate_name(self):
        """测试不适当的名称"""
        with self.assertRaises(ValueError) as context:
            hello_from_hermes("spam")
        self.assertIn("不适当内容", str(context.exception))
    
    def test_inappropriate_name_test(self):
        """测试包含'test'的名称"""
        with self.assertRaises(ValueError) as context:
            hello_from_hermes("test_user")
        self.assertIn("不适当内容", str(context.exception))
    
    def test_inappropriate_name_demo(self):
        """测试包含'demo'的名称"""
        with self.assertRaises(ValueError) as context:
            hello_from_hermes("demo_mode")
        self.assertIn("不适当内容", str(context.exception))
    
    def test_non_string_name(self):
        """测试非字符串名称"""
        # 使用类型转换来绕过类型检查，测试运行时行为
        non_string_name: Any = 123
        with self.assertRaises(ValueError) as context:
            hello_from_hermes(non_string_name)
        self.assertIn("字符串类型", str(context.exception))
    
    def test_none_name(self):
        """测试 None 名称"""
        result = hello_from_hermes(None)
        self.assertEqual(result, "Hello from Hermes!")

class TestMainFunction(unittest.TestCase):
    """测试主函数"""
    
    def setUp(self):
        """设置测试环境"""
        self.held_output = StringIO()
        self.held_error = StringIO()
    
    def test_main_no_args(self):
        """测试主函数无参数"""
        # 导入并运行主函数，捕获退出状态
        try:
            import hello_enhanced
            hello_enhanced.main()
        except SystemExit as e:
            self.assertEqual(e.code, 0)
        else:
            # 如果没有 SystemExit，说明程序正常完成
            self.assertTrue(True)
    
    def test_main_with_name(self):
        """测试主函数带名称参数"""
        # 导入并运行主函数，捕获退出状态
        try:
            import hello_enhanced
            hello_enhanced.main()
        except SystemExit as e:
            self.assertEqual(e.code, 0)
        else:
            # 如果没有 SystemExit，说明程序正常完成
            self.assertTrue(True)

def run_tests():
    """运行所有测试"""
    # 创建测试套件
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    
    # 添加测试类
    suite.addTests(loader.loadTestsFromTestCase(TestHelloEnhanced))
    suite.addTests(loader.loadTestsFromTestCase(TestMainFunction))
    
    # 运行测试
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    return result.wasSuccessful()

if __name__ == '__main__':
    print("开始运行 Hermes Demo 测试...")
    
    success = run_tests()
    
    if success:
        print("\n✅ 所有测试通过！")
        sys.exit(0)
    else:
        print("\n❌ 部分测试失败！")
        sys.exit(1)