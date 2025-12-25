from pathlib import Path
from huggingface_hub import snapshot_download
import argparse

"""
下载或同步 Hugging Face 上的数据集到本地 data_cat_dog/ 目录。
数据集需包含如下结构：
  cat/
  dog/

示例：
  python download_dataset.py --repo your-username/cat-dog-images --revision main
"""

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo", required=True, help="Hugging Face 数据集仓库名，如 your-username/cat-dog-images")
    parser.add_argument("--revision", default=None, help="可选：分支或tag（默认最新）")
    parser.add_argument("--dest", default=str(Path(__file__).resolve().parent / "data_cat_dog"), help="下载到的本地目录")
    args = parser.parse_args()

    dest = Path(args.dest)
    dest.mkdir(parents=True, exist_ok=True)

    local_dir = snapshot_download(
        repo_id=args.repo,
        revision=args.revision,
        local_dir=dest,
        local_dir_use_symlinks=False,
        allow_patterns=["*.jpg", "*.jpeg", "*.png", "*.bmp", "cat/*", "dog/*"],
    )
    print(f"数据集已同步到：{local_dir}")

if __name__ == "__main__":
    main()
