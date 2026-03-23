#!/usr/bin/env python3
"""
Bubble Diagram Generator for Level Design (SVG Version)
专业级关卡气泡图生成器 - 黑白线稿风格 - SVG 输出
"""

import xml.etree.ElementTree as ET
from typing import List, Dict, Tuple
import math
import os

class BubbleDiagramSVG:
    """关卡气泡图生成器（SVG 版本）"""
    
    def __init__(self, title: str = "Level Bubble Diagram", width: int = 1200, height: int = 900):
        self.title = title
        self.width = width
        self.height = height
        self.nodes = []
        self.connections = []
        
    def add_node(self, id: str, label: str, node_type: str, 
                 position: Tuple[float, float] = None, size: float = 1.0):
        """添加节点（区域）"""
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
        """添加连接（通道）"""
        connection = {
            'from': from_id,
            'to': to_id,
            'type': connection_type,
            'bidirectional': bidirectional
        }
        self.connections.append(connection)
        
    def _auto_layout(self):
        """自动布局算法"""
        if all(node['position'] is not None for node in self.nodes):
            return
            
        # 简单的网格布局
        n = len(self.nodes)
        cols = int(math.ceil(math.sqrt(n)))
        rows = int(math.ceil(n / cols))
        
        # 计算间距
        spacing_x = (self.width - 200) / (cols + 1)
        spacing_y = (self.height - 200) / (rows + 1)
        
        idx = 0
        for i in range(rows):
            for j in range(cols):
                if idx < n and self.nodes[idx]['position'] is None:
                    x = 100 + (j + 1) * spacing_x
                    y = 150 + (i + 1) * spacing_y
                    self.nodes[idx]['position'] = (x, y)
                idx += 1
                
    def _get_node_style(self, node_type: str) -> Dict:
        """获取节点样式"""
        styles = {
            'start': {'shape': 'circle', 'fill': 'none', 'stroke-width': 3},
            'end': {'shape': 'circle', 'fill': 'none', 'stroke-width': 3},
            'combat': {'shape': 'rect', 'fill': 'none', 'stroke-width': 2},
            'stealth': {'shape': 'circle', 'fill': 'none', 'stroke-width': 1.5},
            'puzzle': {'shape': 'diamond', 'fill': 'none', 'stroke-width': 1.5},
            'objective': {'shape': 'rect', 'fill': '#e0e0e0', 'stroke-width': 3},
            'safe': {'shape': 'circle', 'fill': '#f0f0f0', 'stroke-width': 1.5},
            'transition': {'shape': 'rect', 'fill': 'none', 'stroke-width': 1},
        }
        return styles.get(node_type, {'shape': 'circle', 'fill': 'none', 'stroke-width': 1.5})
        
    def _get_connection_style(self, connection_type: str) -> Dict:
        """获取连接样式"""
        styles = {
            'main': {'stroke-dasharray': 'none', 'stroke-width': 3},
            'alternate': {'stroke-dasharray': '10,5', 'stroke-width': 2},
            'hidden': {'stroke-dasharray': '2,3', 'stroke-width': 1.5},
            'escape': {'stroke-dasharray': '15,5,5,5', 'stroke-width': 2},
        }
        return styles.get(connection_type, {'stroke-dasharray': 'none', 'stroke-width': 2})
        
    def _create_arrow_marker(self, svg: ET.Element, marker_id: str, stroke_width: float):
        """创建箭头标记"""
        defs = svg.find('defs')
        if defs is None:
            defs = ET.SubElement(svg, 'defs')
            
        marker = ET.SubElement(defs, 'marker', {
            'id': marker_id,
            'markerWidth': '10',
            'markerHeight': '10',
            'refX': '9',
            'refY': '3',
            'orient': 'auto',
            'markerUnits': 'strokeWidth'
        })
        
        ET.SubElement(marker, 'path', {
            'd': 'M0,0 L0,6 L9,3 z',
            'fill': 'black'
        })
        
    def _draw_node(self, svg: ET.Element, node: Dict):
        """绘制节点"""
        x, y = node['position']
        size = node['size'] * 60  # 基础大小
        style = self._get_node_style(node['type'])
        
        # 创建节点组
        g = ET.SubElement(svg, 'g', {'class': f"node node-{node['type']}"})
        
        # 绘制形状
        if style['shape'] == 'circle':
            ET.SubElement(g, 'circle', {
                'cx': str(x),
                'cy': str(y),
                'r': str(size / 2),
                'fill': style['fill'],
                'stroke': 'black',
                'stroke-width': str(style['stroke-width'])
            })
        elif style['shape'] == 'rect':
            ET.SubElement(g, 'rect', {
                'x': str(x - size * 0.6),
                'y': str(y - size * 0.4),
                'width': str(size * 1.2),
                'height': str(size * 0.8),
                'fill': style['fill'],
                'stroke': 'black',
                'stroke-width': str(style['stroke-width'])
            })
        elif style['shape'] == 'diamond':
            points = [
                (x, y - size * 0.5),
                (x + size * 0.5, y),
                (x, y + size * 0.5),
                (x - size * 0.5, y)
            ]
            points_str = ' '.join([f"{px},{py}" for px, py in points])
            ET.SubElement(g, 'polygon', {
                'points': points_str,
                'fill': style['fill'],
                'stroke': 'black',
                'stroke-width': str(style['stroke-width'])
            })
            
        # 绘制标签（支持多行）
        lines = node['label'].split('\n')
        for i, line in enumerate(lines):
            dy = (i - (len(lines) - 1) / 2) * 18
            ET.SubElement(g, 'text', {
                'x': str(x),
                'y': str(y + dy),
                'text-anchor': 'middle',
                'dominant-baseline': 'middle',
                'font-family': 'Arial, sans-serif',
                'font-size': '14',
                'font-weight': 'bold',
                'fill': 'black'
            }).text = line
            
    def _draw_connection(self, svg: ET.Element, connection: Dict):
        """绘制连接"""
        from_node = next(n for n in self.nodes if n['id'] == connection['from'])
        to_node = next(n for n in self.nodes if n['id'] == connection['to'])
        
        x1, y1 = from_node['position']
        x2, y2 = to_node['position']
        
        style = self._get_connection_style(connection['type'])
        
        # 创建箭头标记
        marker_id = f"arrow-{connection['type']}"
        self._create_arrow_marker(svg, marker_id, style['stroke-width'])
        
        # 绘制线条
        line_attrs = {
            'x1': str(x1),
            'y1': str(y1),
            'x2': str(x2),
            'y2': str(y2),
            'stroke': 'black',
            'stroke-width': str(style['stroke-width']),
            'marker-end': f"url(#{marker_id})"
        }
        
        if style['stroke-dasharray'] != 'none':
            line_attrs['stroke-dasharray'] = style['stroke-dasharray']
            
        ET.SubElement(svg, 'line', line_attrs)
        
        # 如果是双向，绘制反向箭头
        if connection['bidirectional']:
            reverse_marker_id = f"arrow-reverse-{connection['type']}"
            self._create_arrow_marker(svg, reverse_marker_id, style['stroke-width'])
            
            reverse_attrs = line_attrs.copy()
            reverse_attrs['x1'], reverse_attrs['x2'] = reverse_attrs['x2'], reverse_attrs['x1']
            reverse_attrs['y1'], reverse_attrs['y2'] = reverse_attrs['y2'], reverse_attrs['y1']
            reverse_attrs['marker-end'] = f"url(#{reverse_marker_id})"
            
            ET.SubElement(svg, 'line', reverse_attrs)
            
    def generate(self, output_path: str):
        """生成 SVG"""
        # 展开路径中的 ~
        output_path = os.path.expanduser(output_path)
        
        # 自动布局
        self._auto_layout()
        
        # 创建 SVG 根元素
        svg = ET.Element('svg', {
            'xmlns': 'http://www.w3.org/2000/svg',
            'width': str(self.width),
            'height': str(self.height),
            'viewBox': f"0 0 {self.width} {self.height}"
        })
        
        # 添加白色背景
        ET.SubElement(svg, 'rect', {
            'width': str(self.width),
            'height': str(self.height),
            'fill': 'white'
        })
        
        # 添加标题
        ET.SubElement(svg, 'text', {
            'x': str(self.width / 2),
            'y': '40',
            'text-anchor': 'middle',
            'font-family': 'Arial, sans-serif',
            'font-size': '24',
            'font-weight': 'bold',
            'fill': 'black'
        }).text = self.title
        
        # 添加图例
        self._add_legend(svg)
        
        # 绘制连接（先绘制，这样节点在上层）
        for connection in self.connections:
            self._draw_connection(svg, connection)
            
        # 绘制节点
        for node in self.nodes:
            self._draw_node(svg, node)
            
        # 保存 SVG
        tree = ET.ElementTree(svg)
        ET.indent(tree, space='  ')
        tree.write(output_path, encoding='utf-8', xml_declaration=True)
        
        print(f"✅ Bubble diagram saved to: {output_path}")
        print(f"   Open in browser to view, or convert to PDF with:")
        print(f"   rsvg-convert -f pdf -o output.pdf {output_path}")
        
    def _add_legend(self, svg: ET.Element):
        """添加图例"""
        legend_x = self.width - 200
        legend_y = 80
        
        legend_items = [
            ('Node Types:', None),
            ('Start/End', 'start'),
            ('Combat', 'combat'),
            ('Stealth', 'stealth'),
            ('Objective', 'objective'),
            ('', None),
            ('Connection Types:', None),
            ('Main Path', 'main'),
            ('Alternate', 'alternate'),
            ('Hidden', 'hidden'),
            ('Escape', 'escape'),
        ]
        
        for i, (label, item_type) in enumerate(legend_items):
            y = legend_y + i * 25
            
            if item_type is None:
                # 标题
                ET.SubElement(svg, 'text', {
                    'x': str(legend_x),
                    'y': str(y),
                    'font-family': 'Arial, sans-serif',
                    'font-size': '12',
                    'font-weight': 'bold' if label else 'normal',
                    'fill': 'black'
                }).text = label
            elif item_type in ['start', 'combat', 'stealth', 'objective']:
                # 节点类型
                style = self._get_node_style(item_type)
                if style['shape'] == 'circle':
                    ET.SubElement(svg, 'circle', {
                        'cx': str(legend_x + 10),
                        'cy': str(y - 5),
                        'r': '8',
                        'fill': style['fill'],
                        'stroke': 'black',
                        'stroke-width': '1'
                    })
                elif style['shape'] == 'rect':
                    ET.SubElement(svg, 'rect', {
                        'x': str(legend_x + 2),
                        'y': str(y - 13),
                        'width': '16',
                        'height': '16',
                        'fill': style['fill'],
                        'stroke': 'black',
                        'stroke-width': '1'
                    })
                    
                ET.SubElement(svg, 'text', {
                    'x': str(legend_x + 25),
                    'y': str(y),
                    'font-family': 'Arial, sans-serif',
                    'font-size': '11',
                    'fill': 'black'
                }).text = label
            else:
                # 连接类型
                style = self._get_connection_style(item_type)
                line_attrs = {
                    'x1': str(legend_x),
                    'y1': str(y - 5),
                    'x2': str(legend_x + 20),
                    'y2': str(y - 5),
                    'stroke': 'black',
                    'stroke-width': '2'
                }
                if style['stroke-dasharray'] != 'none':
                    line_attrs['stroke-dasharray'] = style['stroke-dasharray']
                    
                ET.SubElement(svg, 'line', line_attrs)
                
                ET.SubElement(svg, 'text', {
                    'x': str(legend_x + 25),
                    'y': str(y),
                    'font-family': 'Arial, sans-serif',
                    'font-size': '11',
                    'fill': 'black'
                }).text = label


# 示例：刺客信条风格的关卡
def example_assassins_creed():
    """示例：刺客信条风格的关卡"""
    diagram = BubbleDiagramSVG("Assassin's Creed Style - Infiltration Mission")
    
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
    diagram.generate('~/Desktop/bubble-diagram-generator/example_ac.svg')


if __name__ == '__main__':
    example_assassins_creed()
