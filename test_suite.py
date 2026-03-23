#!/usr/bin/env python3
"""
Bubble Diagram Generator - Test Suite
测试套件：生成多个示例并验证功能
"""

import os
import sys

# 添加当前目录到 Python 路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from bubble_diagram_svg import BubbleDiagramSVG


def test_assassins_creed():
    """测试 1：刺客信条风格 - 潜入任务"""
    print("🧪 Test 1: Assassin's Creed Style - Infiltration Mission")
    
    diagram = BubbleDiagramSVG("Assassin's Creed Style - Infiltration Mission", 1200, 900)
    
    # 添加节点
    diagram.add_node('start', 'Rooftop Entry\n(Start)', 'start', (200, 300), 1.0)
    diagram.add_node('courtyard', 'Courtyard\n(3 Guards)', 'combat', (400, 300), 1.5)
    diagram.add_node('garden', 'Garden\n(Stealth)', 'stealth', (400, 500), 1.2)
    diagram.add_node('building', 'Main Building\n(Objective)', 'objective', (650, 300), 1.3)
    diagram.add_node('tower', 'Guard Tower\n(Optional)', 'combat', (650, 150), 0.8)
    diagram.add_node('escape', 'River Escape\n(End)', 'end', (850, 300), 1.0)
    
    # 添加连接
    diagram.add_connection('start', 'courtyard', 'main')
    diagram.add_connection('courtyard', 'building', 'main')
    diagram.add_connection('courtyard', 'garden', 'alternate')
    diagram.add_connection('garden', 'building', 'hidden')
    diagram.add_connection('building', 'tower', 'alternate')
    diagram.add_connection('building', 'escape', 'escape')
    diagram.add_connection('tower', 'escape', 'alternate')
    
    # 生成 SVG
    output_path = os.path.expanduser('~/Desktop/bubble-diagram-generator/test_1_ac.svg')
    diagram.generate(output_path)
    print(f"   ✅ Generated: {output_path}\n")
    
    return output_path


def test_gta_style():
    """测试 2：GTA 风格 - 抢劫任务"""
    print("🧪 Test 2: GTA Style - Heist Mission")
    
    diagram = BubbleDiagramSVG("GTA Style - Bank Heist Mission", 1400, 900)
    
    # 添加节点
    diagram.add_node('start', 'Planning Room\n(Start)', 'start', (150, 400), 1.0)
    diagram.add_node('approach', 'Approach\n(Stealth/Loud)', 'stealth', (350, 400), 1.3)
    diagram.add_node('entrance', 'Bank Entrance\n(Combat)', 'combat', (550, 400), 1.4)
    diagram.add_node('vault', 'Vault\n(Objective)', 'objective', (750, 400), 1.5)
    diagram.add_node('alarm', 'Alarm Triggered\n(Optional)', 'combat', (550, 250), 1.0)
    diagram.add_node('hostage', 'Hostage Room\n(Optional)', 'safe', (550, 550), 1.0)
    diagram.add_node('escape_roof', 'Roof Escape\n(Alternate)', 'escape', (950, 250), 1.2)
    diagram.add_node('escape_street', 'Street Escape\n(Main)', 'escape', (950, 400), 1.2)
    diagram.add_node('escape_tunnel', 'Tunnel Escape\n(Hidden)', 'escape', (950, 550), 1.2)
    diagram.add_node('end', 'Safe House\n(End)', 'end', (1150, 400), 1.0)
    
    # 添加连接
    diagram.add_connection('start', 'approach', 'main')
    diagram.add_connection('approach', 'entrance', 'main')
    diagram.add_connection('entrance', 'vault', 'main')
    diagram.add_connection('entrance', 'alarm', 'alternate')
    diagram.add_connection('entrance', 'hostage', 'alternate')
    diagram.add_connection('vault', 'escape_roof', 'alternate')
    diagram.add_connection('vault', 'escape_street', 'main')
    diagram.add_connection('vault', 'escape_tunnel', 'hidden')
    diagram.add_connection('escape_roof', 'end', 'main')
    diagram.add_connection('escape_street', 'end', 'main')
    diagram.add_connection('escape_tunnel', 'end', 'hidden')
    
    # 生成 SVG
    output_path = os.path.expanduser('~/Desktop/bubble-diagram-generator/test_2_gta.svg')
    diagram.generate(output_path)
    print(f"   ✅ Generated: {output_path}\n")
    
    return output_path


def test_zelda_style():
    """测试 3：塞尔达风格 - 地牢探索"""
    print("🧪 Test 3: Zelda Style - Dungeon Exploration")
    
    diagram = BubbleDiagramSVG("Zelda Style - Dungeon Exploration", 1200, 1000)
    
    # 添加节点
    diagram.add_node('entrance', 'Entrance\n(Start)', 'start', (600, 150), 1.0)
    diagram.add_node('hall', 'Main Hall\n(Safe)', 'safe', (600, 300), 1.5)
    diagram.add_node('west_room', 'West Room\n(Puzzle)', 'puzzle', (350, 450), 1.2)
    diagram.add_node('east_room', 'East Room\n(Combat)', 'combat', (850, 450), 1.2)
    diagram.add_node('key_room', 'Key Room\n(Hidden)', 'objective', (350, 650), 1.0)
    diagram.add_node('treasure', 'Treasure Room\n(Optional)', 'safe', (850, 650), 1.0)
    diagram.add_node('boss', 'Boss Room\n(Objective)', 'combat', (600, 800), 1.8)
    diagram.add_node('exit', 'Exit Portal\n(End)', 'end', (600, 950), 1.0)
    
    # 添加连接
    diagram.add_connection('entrance', 'hall', 'main')
    diagram.add_connection('hall', 'west_room', 'main')
    diagram.add_connection('hall', 'east_room', 'main')
    diagram.add_connection('west_room', 'key_room', 'hidden')
    diagram.add_connection('east_room', 'treasure', 'alternate')
    diagram.add_connection('west_room', 'boss', 'main')
    diagram.add_connection('east_room', 'boss', 'main')
    diagram.add_connection('key_room', 'boss', 'hidden')
    diagram.add_connection('boss', 'exit', 'main')
    
    # 生成 SVG
    output_path = os.path.expanduser('~/Desktop/bubble-diagram-generator/test_3_zelda.svg')
    diagram.generate(output_path)
    print(f"   ✅ Generated: {output_path}\n")
    
    return output_path


def test_auto_layout():
    """测试 4：自动布局功能"""
    print("🧪 Test 4: Auto Layout Test")
    
    diagram = BubbleDiagramSVG("Auto Layout Test - Simple Linear Level", 1200, 600)
    
    # 添加节点（不指定位置，测试自动布局）
    diagram.add_node('start', 'Start', 'start', None, 1.0)
    diagram.add_node('area1', 'Area 1', 'combat', None, 1.2)
    diagram.add_node('area2', 'Area 2', 'stealth', None, 1.2)
    diagram.add_node('area3', 'Area 3', 'puzzle', None, 1.2)
    diagram.add_node('objective', 'Objective', 'objective', None, 1.5)
    diagram.add_node('end', 'End', 'end', None, 1.0)
    
    # 添加连接
    diagram.add_connection('start', 'area1', 'main')
    diagram.add_connection('area1', 'area2', 'main')
    diagram.add_connection('area2', 'area3', 'main')
    diagram.add_connection('area3', 'objective', 'main')
    diagram.add_connection('objective', 'end', 'main')
    
    # 生成 SVG
    output_path = os.path.expanduser('~/Desktop/bubble-diagram-generator/test_4_auto_layout.svg')
    diagram.generate(output_path)
    print(f"   ✅ Generated: {output_path}\n")
    
    return output_path


def run_all_tests():
    """运行所有测试"""
    print("=" * 60)
    print("Bubble Diagram Generator - Test Suite")
    print("=" * 60)
    print()
    
    results = []
    
    try:
        results.append(('Test 1: AC Style', test_assassins_creed()))
    except Exception as e:
        print(f"   ❌ Test 1 failed: {e}\n")
        results.append(('Test 1: AC Style', None))
    
    try:
        results.append(('Test 2: GTA Style', test_gta_style()))
    except Exception as e:
        print(f"   ❌ Test 2 failed: {e}\n")
        results.append(('Test 2: GTA Style', None))
    
    try:
        results.append(('Test 3: Zelda Style', test_zelda_style()))
    except Exception as e:
        print(f"   ❌ Test 3 failed: {e}\n")
        results.append(('Test 3: Zelda Style', None))
    
    try:
        results.append(('Test 4: Auto Layout', test_auto_layout()))
    except Exception as e:
        print(f"   ❌ Test 4 failed: {e}\n")
        results.append(('Test 4: Auto Layout', None))
    
    # 总结
    print("=" * 60)
    print("Test Summary")
    print("=" * 60)
    
    passed = sum(1 for _, path in results if path is not None)
    total = len(results)
    
    for name, path in results:
        status = "✅ PASS" if path else "❌ FAIL"
        print(f"{status} - {name}")
        if path:
            print(f"         {path}")
    
    print()
    print(f"Total: {passed}/{total} tests passed")
    print()
    
    if passed == total:
        print("🎉 All tests passed!")
    else:
        print(f"⚠️  {total - passed} test(s) failed")
    
    print()
    print("=" * 60)
    
    return results


if __name__ == '__main__':
    run_all_tests()
