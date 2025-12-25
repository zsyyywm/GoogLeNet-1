# GoogLeNet 猫狗二分类

基于 PyTorch 的简易 GoogLeNet 猫/狗二分类实现，包含数据划分、训练、验证、测试与推理。

## 环境依赖
- Python 3.8+
- PyTorch + torchvision
- pandas, matplotlib, pillow

示例（conda）：
```powershell
conda create -n pytorch_env python=3.10 pytorch torchvision torchaudio -c pytorch
conda activate pytorch_env
pip install pandas matplotlib pillow
```

## 代码与文件说明
- [model.py](model.py)：定义 Inception 模块和 GoogLeNet 主体，输出维度为 2（猫/狗）。包含权重初始化和一个用于查看网络结构的 `__main__` 示例。
- [model_train.py](model_train.py)：训练入口。读取 `data/train`，做 80/20 划分，训练并保存验证集最佳权重到 `best_model.pth`（脚本同级相对路径）。结束后绘制损失和准确率曲线。
- [model_test.py](model_test.py)：测试/推理入口。加载 `best_model.pth`，在 `data/test` 评估准确率，并打印每张图片的预测与真实标签；附带单张图片推理的示例（注释状态）。
- [data_partitioning.py](data_partitioning.py)：从 `data_cat_dog` 读取原始图片（相对路径），按 9:1 划分复制到 `data/train` 和 `data/test` 目录。运行一次即可完成数据准备。
- [mean_std.py](mean_std.py)：遍历 `data_cat_dog` 计算图像通道均值/方差，用于自定义归一化参数。
- [download_dataset.py](download_dataset.py)：从 Hugging Face 同步数据集到本地 `data_cat_dog/`。
- [.gitignore](.gitignore)：忽略本地数据集目录与缓存，避免把数据集推到 GitHub。
- 资源文件：`data/`、`data_cat_dog/` 及示例图片。

## 数据集结构
训练/测试所需目录（`data_partitioning.py` 会自动创建并拷贝）：
```
data/
  train/
    cat/
    dog/
  test/
    cat/
    dog/
```
将猫/狗图片放入 `data_cat_dog/cat` 与 `data_cat_dog/dog`，然后运行数据划分脚本，或直接手动整理上述结构。

## 数据集特征与预处理
- 类别：`cat`、`dog` 二分类。
- 图像格式：建议使用 `jpg/jpeg/png/bmp`，任何彩色 RGB 图像均可。
- 输入尺寸：统一 `Resize(224, 224)`，再 `ToTensor()`。
- 归一化：使用通道均值/标准差（从 `mean_std.py` 统计得出）
  - 均值（RGB）：`[0.162, 0.151, 0.138]`
  - 标准差（RGB）：`[0.058, 0.052, 0.047]`
  - 与训练/测试中 `Normalize` 参数保持一致。
  
> 若使用不同数据集，建议先运行 `mean_std.py` 重新统计并替换上述参数，以获得更稳定的训练效果。

## 运行流程
1) 数据划分（可选，若已就绪可跳过）：
```powershell
python data_partitioning.py
```
2) 训练（生成 `best_model.pth`）：
```powershell
python model_train.py
```
输出：
- `best_model.pth`：验证集准确率最高的权重（保存在项目根目录，与脚本同级）。
- 终端打印训练/验证 loss 与 acc；结束时弹出曲线图。

3) 测试/批量推理（需要已有 `best_model.pth`）：
```powershell
python model_test.py
```
输出：
- `data/test` 的整体准确率
- 每张图片的预测标签与真实标签

4) 单张图片推理：
在 [model_test.py](model_test.py) 底部有注释示例，按需取消注释并替换图片路径即可。

## 使用 Hugging Face 托管数据集
将数据集托管到 Hugging Face（推荐），本项目通过同步脚本拉取：

1) 上传到 Hugging Face（数据集仓库），目录结构需包含：
```
cat/
dog/
```
2) 本地拉取数据集：
```powershell
pip install huggingface_hub
python download_dataset.py --repo <你的用户名>/<数据集仓库> --revision main
```
3) 划分并生成 `data/train` 与 `data/test`：
```powershell
python data_partitioning.py
```

## 常见问题
- PowerShell 提示找不到 `conda`：使用 “Conda PowerShell Prompt”，或执行 `<你的conda路径>\Scripts\conda.exe init powershell` 后重开终端。
- 有 GPU 且 CUDA 可用时自动走 GPU；否则回落到 CPU。

## 提交到 GitHub 的建议
- 已在 [.gitignore](.gitignore) 忽略 `data/` 与 `data_cat_dog/`，避免数据集被提交。
- 仅提交源码与文档，数据集通过 Hugging Face 同步脚本按需拉取。
