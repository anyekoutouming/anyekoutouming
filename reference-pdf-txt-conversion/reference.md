# PDF-TXT 转换执行速查

## 1. 书库 / 外部目录批量转换

预览：
python scripts/books/convert_books_to_txt.py

执行单源小批次：
python scripts/books/convert_books_to_txt.py --apply --source 书 --batch 20

执行全部来源：
python scripts/books/convert_books_to_txt.py --apply --source all --batch 20

输出位置：
- 03-resource/books-txt/
- 03-resource/books-txt/_manifest.json
- 03-resource/books-txt/_conversion_log_*.json

## 2. OCR 候选板批处理

示例：
python 05-scripts/batch_ocr_from_board.py --input-csv 02-references/management/refined/reference-ocr-candidates-demo.csv --workspace-root . --references-root 02-references --limit 10

实际写入：
python 05-scripts/batch_ocr_from_board.py --input-csv 02-references/management/refined/reference-ocr-candidates-demo.csv --workspace-root . --references-root 02-references --limit 10 --apply

常用参数：
- --dpi 300
- --force-ocr
- --min-direct-chars 80
- --overwrite-existing

输出位置：
- 02-references/management/refined/reference-ocr-batch-*.csv
- 02-references/management/refined/reference-ocr-batch-*.md

## 3. 预检 / 状态查看

- scripts/classify_pdfs.py
- scripts/check_conversion_status.bat
- check_ocr_progress.bat

## 4. 默认执行原则

1. 先 dry-run
2. 再 small batch
3. 再扩批
4. 差质量文件标记 needs_ocr，不伪造完成状态
