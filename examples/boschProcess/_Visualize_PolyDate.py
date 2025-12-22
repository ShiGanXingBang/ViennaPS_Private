#!/usr/bin/env python3
"""
可视化 ViennaPS 生成的 VTP 和 VTU 文件
Usage:
    python Visualize_PolyDate.py boschProcessSimulate_0.vtp
    python Visualize_PolyDate.py boschProcessSimulate_final_volume.vtu
    python Visualize_PolyDate.py boschProcessSimulate_0.vtp output_0.png
"""

import sys
import vtk
import os
from pathlib import Path

def visualize_vtp_vtu(filename, output_png=None):
    """
    使用 VTK 渲染和显示 VTP/VTU 文件
    
    Parameters:
    -----------
    filename : str
        VTP 或 VTU 文件路径（绝对路径或相对路径）
    output_png : str, optional
        输出图像的路径，如果不指定则显示窗口
    """
    
    # 获取脚本所在目录
    script_dir = Path(__file__).parent.absolute()
    
    # 处理文件路径
    file_path = Path(filename)
    if not file_path.is_absolute():
        file_path = script_dir / filename
    
    # 检查文件是否存在
    if not file_path.exists():
        print(f"❌ 错误: 文件 '{file_path}' 不存在")
        print(f"   请确保文件在: {script_dir}")
        sys.exit(1)
    
    print(f"✓ 找到文件: {file_path}")
    
    # 获取文件扩展名
    ext = file_path.suffix.lower()
    
    # 根据文件类型选择合适的读取器
    if ext == '.vtp':
        reader = vtk.vtkXMLPolyDataReader()
        print("✓ 使用 VTP 读取器")
    elif ext == '.vtu':
        reader = vtk.vtkXMLUnstructuredGridReader()
        print("✓ 使用 VTU 读取器")
    else:
        print(f"❌ 错误: 不支持的文件格式 '{ext}'")
        sys.exit(1)
    
    reader.SetFileName(str(file_path))
    reader.Update()
    
    # 获取数据
    if ext == '.vtu':
        # 对于 VTU 文件，需要提取表面
        data = reader.GetOutput()
        print(f"✓ VTU 数据加载成功，包含 {data.GetNumberOfCells()} 个单元")
        surf = vtk.vtkDataSetSurfaceFilter()
        surf.SetInputData(data)
        surf.Update()
        surface = surf.GetOutput()
        print(f"✓ 表面提取成功，包含 {surface.GetNumberOfCells()} 个表面单元")
    else:
        surface = reader.GetOutput()
        print(f"✓ VTP 数据加载成功，包含 {surface.GetNumberOfCells()} 个单元")
    
    # 创建 Mapper 和 Actor
    mapper = vtk.vtkPolyDataMapper()
    mapper.SetInputData(surface)
    
    # 尝试使用材料颜色进行映射
    point_data = surface.GetPointData()
    cell_data = surface.GetCellData()
    
    print(f"✓ 点数据数组: {[point_data.GetArrayName(i) for i in range(point_data.GetNumberOfArrays())]}")
    print(f"✓ 单元数据数组: {[cell_data.GetArrayName(i) for i in range(cell_data.GetNumberOfArrays())]}")
    
    if cell_data.GetArray('Material') is not None:
        mapper.SetScalarModeToUseCellData()
        mapper.SelectColorArray('Material')
        mapper.ScalarVisibilityOn()
        mapper.SetColorModeToMapScalars()
        print("✓ 启用材料颜色映射")
        
        # 创建查找表用于材料
        lut = vtk.vtkLookupTable()
        array_range = cell_data.GetArray('Material').GetRange()
        num_materials = int(array_range[1] - array_range[0]) + 1
        lut.SetNumberOfTableValues(num_materials)
        lut.SetRange(array_range)
        
        # 定义材料颜色
        colors = [
            [0.8, 0.8, 0.8],  # 浅灰色 - 背景
            [0.2, 0.4, 0.8],  # 蓝色 - Si
            [0.8, 0.2, 0.2],  # 红色 - Mask
            [0.2, 0.8, 0.2],  # 绿色 - Polymer
        ]
        
        for i in range(num_materials):
            if i < len(colors):
                color = colors[i]
            else:
                color = [0.5, 0.5, 0.5]
            lut.SetTableValue(i, color[0], color[1], color[2], 1.0)
        
        lut.Build()
        mapper.SetLookupTable(lut)
    else:
        # 默认颜色
        mapper.ScalarVisibilityOff()
        print("✓ 使用默认颜色")
    
    actor = vtk.vtkActor()
    actor.SetMapper(mapper)
    
    # 创建渲染器
    renderer = vtk.vtkRenderer()
    renderer.AddActor(actor)
    renderer.SetBackground(0.1, 0.1, 0.15)
    
    # 创建渲染窗口
    render_window = vtk.vtkRenderWindow()
    render_window.AddRenderer(renderer)
    render_window.SetSize(1200, 900)
    render_window.SetWindowName(f"ViennaPS Visualization: {file_path.name}")
    
    # 自动调整相机
    renderer.ResetCamera()
    camera = renderer.GetActiveCamera()
    camera.Azimuth(45)
    camera.Elevation(30)
    
    # 如果指定了输出文件，生成 PNG
    if output_png:
        # 处理输出路径
        output_path = Path(output_png)
        if not output_path.is_absolute():
            output_path = script_dir / output_png
        
        # 创建输出目录如果不存在
        output_path.parent.mkdir(parents=True, exist_ok=True)
        
        print(f"\n📸 准备生成截图...")
        render_window.OffScreenRenderingOn()
        render_window.Render()
        
        # 保存截图
        win_to_image = vtk.vtkWindowToImageFilter()
        win_to_image.SetInput(render_window)
        win_to_image.Update()
        
        writer = vtk.vtkPNGWriter()
        writer.SetFileName(str(output_path))
        writer.SetInputConnection(win_to_image.GetOutputPort())
        writer.Write()
        
        print(f"✓ 可视化图像已保存到: {output_path}")
        print(f"✓ 文件大小: {output_path.stat().st_size / 1024:.2f} KB")
    else:
        # 交互式显示
        interactor = vtk.vtkRenderWindowInteractor()
        interactor.SetRenderWindow(render_window)
        
        # 添加交互器样式
        style = vtk.vtkInteractorStyleTrackballCamera()
        interactor.SetInteractorStyle(style)
        
        interactor.Initialize()
        print(f"\n🖼️  打开窗口显示: {file_path.name}")
        print("操作指示:")
        print("  - 左键拖动: 旋转")
        print("  - 中键/滚轮: 缩放")
        print("  - 右键拖动: 平移")
        print("  - 按 'q' 或关闭窗口: 退出")
        
        render_window.Render()
        interactor.Start()

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("用法:")
        print("  python Visualize_PolyDate.py <filename.vtp|.vtu> [output.png]")
        print()
        print("示例 (在 boschProcess 目录中运行):")
        print("  # 显示某个时步的表面")
        print("  python Visualize_PolyDate.py boschProcessSimulate_0.vtp")
        print()
        print("  # 显示最终的体积网格")
        print("  python Visualize_PolyDate.py boschProcessSimulate_final_volume.vtu")
        print()
        print("  # 保存为 PNG 图像 (输出到当前目录)")
        print("  python Visualize_PolyDate.py boschProcessSimulate_0.vtp output_0.png")
        print()
        print("  # 保存到指定目录")
        print("  python Visualize_PolyDate.py boschProcessSimulate_0.vtp ../output/output_0.png")
        sys.exit(1)
    
    input_file = sys.argv[1]
    output_file = sys.argv[2] if len(sys.argv) > 2 else None
    
    visualize_vtp_vtu(input_file, output_file)