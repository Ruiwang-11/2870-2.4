from graphviz import Digraph

def create_tm_diagram():
    # 创建有向图，设置渲染引擎和图片格式
    dot = Digraph('TuringMachine', comment='TM for L = {$xw | |w|=x}', format='png')
    
    # 全局设置：从左到右布局，节点形状为圆形
    dot.attr(rankdir='LR', size='10')
    dot.attr('node', shape='circle')

    # 定义特殊节点
    dot.node('start', '', shape='point')
    dot.node('q_acc', 'q_accept', shape='doublecircle')

    # 定义状态转移 (读取 -> 写入, 移动)
    # 格式: (起点, 终点, 标签)
    
    # 1. 开始与初始化
    dot.edge('start', 'q0')
    dot.edge('q0', 'q1', label='$ → $, R')

    # 2. q1: 寻找数字末尾
    dot.edge('q1', 'q1', label='0-9 → R')
    dot.edge('q1', 'q2', label='#, X, _ → L')

    # 3. q2: 十进制借位减法核心
    # 处理 1-9 的情况 (减 1)
    for i in range(1, 10):
        dot.edge('q2', 'q3', label=f'{i} → {i-1}, R')
    # 处理借位 0 -> 9
    dot.edge('q2', 'q2', label='0 → 9, L')
    # 数字减完，进入检查阶段
    dot.edge('q2', 'q5', label='$ → $, R')

    # 4. q3: 跨过数字去标记 #
    dot.edge('q3', 'q3', label='0-9, X → R')
    dot.edge('q3', 'q4', label='# → X, L')

    # 5. q4: 返回最左端的 $
    dot.edge('q4', 'q4', label='0-9, X, # → L')
    dot.edge('q4', 'q1', label='$ → $, R')

    # 6. q5: 收尾验证
    dot.edge('q5', 'q5', label='0, 9, X → R')
    dot.edge('q5', 'q_acc', label='_ → _, R')

    # 渲染并保存
    output_path = dot.render('turing_machine_diagram', view=False)
    print(f"状态转移图已生成: {output_path}")

if __name__ == "__main__":
    try:
        create_tm_diagram()
    except Exception as e:
        print(f"运行失败。请确保已安装 graphviz 软件: \n错误信息: {e}")