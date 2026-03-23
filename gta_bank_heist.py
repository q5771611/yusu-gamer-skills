#!/usr/bin/env python3
"""
GTA 主线任务：银行抢劫
Main Mission: Bank Heist
"""

from bubble_diagram_svg import BubbleDiagramSVG

# 创建图表
diagram = BubbleDiagramSVG("GTA 主线任务：银行抢劫 | Main Mission: Bank Heist", width=1400, height=1000)

# 添加节点（手动布局，模拟真实的空间关系）
# 起点：计划室
diagram.add_node('planning', '计划室\nPlanning Room', 'start', (100, 500), 1.0)

# 接近阶段：两种选择
diagram.add_node('stealth_approach', '潜行接近\nStealth Approach', 'stealth', (300, 350), 1.2)
diagram.add_node('loud_approach', '强攻接近\nLoud Approach', 'combat', (300, 650), 1.2)

# 银行入口
diagram.add_node('bank_entrance', '银行入口\nBank Entrance', 'combat', (500, 500), 1.5)

# 银行内部
diagram.add_node('bank_interior', '银行大厅\nBank Lobby', 'combat', (700, 500), 1.8)

# 金库（主要目标）
diagram.add_node('vault', '金库\nVault', 'objective', (900, 500), 2.0)

# 可选事件
diagram.add_node('alarm', '触发警报\nTrigger Alarm', 'combat', (700, 350), 1.0)
diagram.add_node('hostages', '控制人质\nControl Hostages', 'stealth', (700, 650), 1.0)

# 逃生路线（三种选择）
diagram.add_node('escape_roof', '屋顶逃生\nRoof Escape', 'escape', (1100, 300), 1.3)
diagram.add_node('escape_street', '街道逃生\nStreet Escape', 'escape', (1100, 500), 1.3)
diagram.add_node('escape_tunnel', '隧道逃生\nTunnel Escape', 'escape', (1100, 700), 1.3)

# 终点：安全屋
diagram.add_node('safehouse', '安全屋\nSafe House', 'end', (1300, 500), 1.0)

# 添加连接
# 从计划室到接近阶段
diagram.add_connection('planning', 'stealth_approach', 'alternate', '选择潜行\nChoose Stealth')
diagram.add_connection('planning', 'loud_approach', 'alternate', '选择强攻\nChoose Loud')

# 从接近阶段到银行入口
diagram.add_connection('stealth_approach', 'bank_entrance', 'main', '进入银行\nEnter Bank')
diagram.add_connection('loud_approach', 'bank_entrance', 'main', '强行进入\nForce Entry')

# 从银行入口到银行内部
diagram.add_connection('bank_entrance', 'bank_interior', 'main', '清理大厅\nClear Lobby')

# 可选事件
diagram.add_connection('bank_interior', 'alarm', 'alternate', '触发警报\nTrigger Alarm')
diagram.add_connection('bank_interior', 'hostages', 'alternate', '控制人质\nTake Hostages')

# 从银行内部到金库
diagram.add_connection('bank_interior', 'vault', 'main', '前往金库\nTo Vault')
diagram.add_connection('alarm', 'vault', 'main', '警察到达\nPolice Arrive')
diagram.add_connection('hostages', 'vault', 'main', '谈判时间\nNegotiation')

# 从金库到逃生路线
diagram.add_connection('vault', 'escape_roof', 'escape', '屋顶逃生\nRoof Exit')
diagram.add_connection('vault', 'escape_street', 'escape', '街道逃生\nStreet Exit')
diagram.add_connection('vault', 'escape_tunnel', 'hidden', '隧道逃生\nTunnel Exit')

# 从逃生路线到安全屋
diagram.add_connection('escape_roof', 'safehouse', 'main', '直升机\nHelicopter')
diagram.add_connection('escape_street', 'safehouse', 'main', '驾车逃离\nDrive Away')
diagram.add_connection('escape_tunnel', 'safehouse', 'main', '地下通道\nUnderground')

# 生成 SVG
output_file = 'gta_bank_heist_main_mission.svg'
diagram.generate(output_file)
print(f"✅ GTA 银行抢劫任务气泡图已生成：{output_file}")
print(f"📊 节点数量：12")
print(f"🔗 连接数量：16")
print(f"🎮 任务类型：主线任务 - 银行抢劫")
print(f"⏱️ 预计游戏时长：15-20 分钟")
print(f"\n打开方式：")
print(f"  浏览器：open {output_file}")
print(f"  或直接双击文件")
