#!/usr/bin/env python3
"""
Bubble Diagram Generator for Level Design
专业级关卡气泡图生成器 - 黑白线稿风格
"""

import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.backends.backend_pdf import PdfPages
import numpy as np
from typing import List, Dict, Tuple

class BubbleDiagram:
    """关卡气泡图生成器"""
    
    def __init__(self, title: str = "Level Bubble Diagram"):
        self.title = title
        self.nodes = []
        self.connections = []
        self.fig = None
        self.ax = None
        
    def add_node(self, id: str, label: str, node_type: str, 
                 position: Tuple[float, float] = None, size: float = 1.0):
        """添加节点（区域）
        
        Args:
            id: 节点唯一标识
            label: 显示标签
            node_type: 类型（start/combat/stealth/puzzle/objective/safe/transition/end）
            position: 位置 (x, y)，如果为 None 则自动布局
            size: 相对大小（0.5-2.0）
        """
        node = {
            'id': id,
            'label': label,
            'type': node_type,
            'position': position,
            'size': size
        }
        self.nodes.append(node)
        
    def add_connection(self, from_id: str, to_id: str, 
                      connection_type: str = 'main', bidirectional: bool = False):
        """添加连接（通道）
        
        Args:
            from_id: 起始节点 ID
            to_id: 目标节点 ID
            connection_type: 类型（main/alternate/hidden/escape）
            bidirectional: 是否双向
        """
        connection = {
            'from': from_id,
            'to': to_id,
            'type': connection_type,
            'bidirectional': bidirectional
        }
        self.connections.append(connection)
        
    def _auto_layout(self):
        """自动布局算法（简单的层次布局）"""
        # 如果所有节点都有位置，跳过自动布局
        if all(node['position'] is not None for node in self.nodes):
            return
            
        # 简单的网格布局
        n = len(self.nodes)
        cols = int(np.ceil(np.sqrt(n)))
        rows = int(np.ceil(n / cols))
        
        idx = 0
        for i in range(rows):
            for j in range(cols):
                if idx < n and self.nodes[idx]['position'] is None:
                    self.nodes[idx]['position'] = (j * 3, -i * 3)
                idx += 1
                
    def _get_node_style(self, node_type: str) -> Dict:
        """获取节点样式"""
        styles = {
            'start': {'shape': 'circle', 'fill': False, 'linewidth': 2},
            'end': {'shape': 'circle', 'fill': False, 'linewidth': 2},
            'combat': {'shape': 'rect', 'fill': False, 'linewidth': 1.5},
            'stealth': {'shape': 'circle', 'fill': False, 'linewidth': 1},
            'puzzle': {'shape': 'diamond', 'fill': False, 'linewidth': 1},
            'objective': {'shape': 'rect', 'fill': True, 'linewidth': 2},
            'safe': {'shape': 'circle', 'fill': True, 'linewidth': 1},
            'transition': {'shape': 'rect', 'fill': False, 'linewidth': 0.5},
        }
        return styles.get(node_type, {'shape': 'circle', 'fill': False, 'linewidth': 1})
        
    def _get_connection_style(self, connection_type: str) -> Dict:
        """获取连接样式"""
        styles = {
            'main': {'linestyle': '-', 'linewidth': 2, 'arrow': True},
            'alternate': {'linestyle': '--', 'linewidth': 1.5, 'arrow': True},
            'hidden': {'linestyle': ':', 'linewidth': 1, 'arrow': True},
            'escape': {'linestyle': '-.', 'linewidth': 1.5, 'arrow': True},
        }
        return styles.get(connection_type, {'linestyle': '-', 'linewidth': 1, 'arrow': True})
        
    def _draw_node(self, node: Dict):
        """绘制节点"""
        x, y = node['position']
        size = node['size']
        style = self._get_node_style(node['type'])
        
        # 绘制形状
        if style['shape'] == 'circle':
            circle = patches.Circle((x, y), size * 0.5, 
                                   fill=style['fill'], 
                                   edgecolor='black', 
                                   facecolor='lightgray' if style['fill'] else 'white',
                                   linewidth=style['linewidth'])
            self.ax.add_patch(circle)
        elif style['shape'] == 'rect':
            rect = patches.Rectangle((x - size * 0.4, y - size * 0.3), 
                                    size * 0.8, size * 0.6,
                                    fill=style['fill'],
                                    edgecolor='black',
                                    facecolor='lightgray' if style['fill'] else 'white',
                                    linewidth=style['linewidth'])
            self.ax.add_patch(rect)
        elif style['shape'] == 'diamond':
            diamond = patches.Polygon([
                (x, y + size * 0.4),
                (x + size * 0.4, y),
                (x, y - size * 0.4),
                (x - size * 0.4, y)
            ], fill=style['fill'], edgecolor='black',
               facecolor='lightgray' if style['fill'] else 'white',
               linewidth=style['linewidth'])
            self.ax.add_patch(diamond)
            
        # 绘制标签
        self.ax.text(x, y, node['label'], 
                    ha='center', va='center',
                    fontsize=10, fontweight='bold')
                    
    def _draw_connection(self, connection: Dict):
        """绘制连接"""
        # 找到起始和目标节点
        from_node = next(n for n in self.nodes if n['id'] == connection['from'])
        to_node = next(n for n in self.nodes if n['id'] == connection['to'])
        
        x1, y1 = from_node['position']
        x2, y2 = to_node['position']
        
        style = self._get_connection_style(connection['type'])
        
        # 绘制箭头
        if style['arrow']:
            self.ax.annotate('', xy=(x2, y2), xytext=(x1, y1),
                           arrowprops=dict(arrowstyle='->', 
                                         linestyle=style['linestyle'],
                                         linewidth=style['linewidth'],
                                         color='black'))
        else:
            self.ax.plot([x1, x2], [y1, y2], 
                        linestyle=style['linestyle'],
                        linewidth=style['linewidth'],
                        color='black')
                        
        # 如果是双向，绘制反向箭头
        if connection['bidirectional']:
            self.ax.annotate('', xy=(x1, y1), xytext=(x2, y2),
                           arrowprops=dict(arrowstyle='->', 
                                         linestyle=style['linestyle'],
                                         linewidth=style['linewidth'],
                                         color='black'))
                                         
    def generate(self, output_path: str):
        """生成 PDF"""
        # 自动布局
        self._auto_layout()
        
        # 创建图形
        self.fig, self.ax = plt.subplots(figsize=(11, 8.5))  # Letter size
        self.ax.set_aspect('equal')
        
        # 设置标题
        self.ax.set_title(self.title, fontsize=16, fontweight='bold', pad=20)
        
        # 绘制连接（先绘制，这样节点在上层）
        for connection in self.connections:
            self._draw_connection(connection)
            
        # 绘制节点
        for node in self.nodes:
            self._draw_node(node)
            
        # 设置坐标轴
        self.ax.axis('off')
        
        # 自动调整视图范围
        if self.nodes:
            positions = [n['position'] for n in self.nodes]
            xs = [p[0] for p in positions]
            ys = [p[1] for p in positions]
            margin = 2
            self.ax.set_xlim(min(xs) - margin, max(xs) + margin)
            self.ax.set_ylim(min(ys) - margin, max(ys) + margin)
            
        # 保存为 PDF
        with PdfPages(output_path) as pdf:
            pdf.savefig(self.fig, bbox_inches='tight')
            
        plt.close()
        print(f"✅ Bubble diagram saved to: {output_path}")


# 示例：刺客信条风格的关卡
def example_assassins_creed():
    """示例：刺客信条风格的关卡"""
    diagram = BubbleDiagram("Assassin's Creed Style - Infiltration Mission")
    
    # 添加节点
    diagram.add_node('start', 'Rooftop Entry\n(Start)', 'start', (0, 0), 1.0)
    diagram.add_node('courtyard', 'Courtyard\n(3 Guards)', 'combat', (3, 0), 1.5)
    diagram.add_node('garden', 'Garden\n(Stealth)', 'stealth', (3, -3), 1.2)
    diagram.add_node('building', 'Main Building\n(Objective)', 'objective', (6, 0), 1.3)
    diagram.add_node('tower', 'Guard Tower\n(Optional)', 'combat', (6, 3), 0.8)
    diagram.add_node('escape', 'River Escape\n(End)', 'end', (9, 0), 1.0)
    
    # 添加连接
    diagram.add_connection('start', 'courtyard', 'main')
    diagram.add_connection('courtyard', 'building', 'main')
    diagram.add_connection('courtyard', 'garden', 'alternate')
    diagram.add_connection('garden', 'building', 'hidden')
    diagram.add_connection('building', 'tower', 'alternate')
    diagram.add_connection('building', 'escape', 'escape')
    diagram.add_connection('tower', 'escape', 'alternate')
    
    # 生成 PDF
    diagram.generate('~/Desktop/bubble-diagram-generator/example_ac.pdf')


if __name__ == '__main__':
    example_assassins_creed()
