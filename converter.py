# CSV to JSONL Chat Dataset Converter

A lightweight Python utility designed to convert CSV support datasets into the **JSONL (Chat Markup)** format. This is specifically formatted for fine-tuning Large Language Models (LLMs) like GPT-4, Llama 3, or Mistral.

## 🚀 Features
- **Header Cleaning**: Automatically handles whitespace in CSV headers.
- **BOM Support**: Uses `utf-8-sig` to prevent encoding issues from Excel-exported CSVs.
- **Validation**: Skips empty rows and handles missing columns gracefully.
- **Pre-configured Prompt**: Easily set a global `System Prompt` for your entire dataset.

## 🛠️ Requirements
- Python 3.x

## 📂 Project Structure
- `converter.py`: The main conversion script.
- `dados_suporte.csv`: Your source data (Columns: `pergunta`, `resposta`).
- `dataset_final.jsonl`: The generated output ready for fine-tuning.

## 📖 How to Use
1. Place your CSV file in the root directory.
2. Ensure your CSV has headers named `pergunta` and `resposta`.
3. Run the script:
   ```bash
   python converter.py
