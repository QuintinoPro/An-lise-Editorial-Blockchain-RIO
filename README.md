# Blockchain RIO — Análise Editorial & Web Scraper

Este repositório contém as ferramentas e os dados extraídos do Instagram oficial do **Blockchain RIO**. O objetivo do projeto é analisar o estilo de comunicação da marca e gerar instruções precisas para a criação de novos conteúdos via IA (Gemini).

## 🚀 O que este projeto faz

1.  **Web Scraping:** Coleta sistemática de legendas, datas e tipos de mídia de posts do Instagram (50 posts capturados na base atual).
2.  **Análise Editorial:** Identificação de tom de voz, gatilhos mentais, estruturas de CTA e padrões de abertura.
3.  **Prompt Engineering:** Geração de um "Custom Instruction" para que modelos de IA como o Gemini escrevam exatamente no mesmo estilo da marca.

## 📂 Estrutura de Arquivos

-   `/output/blockchainrio_captions.json`: Base de dados estruturada com 50 posts.
-   `/output/blockchainrio_captions.csv`: Versão em planilha para análise rápida.
-   `/output/blockchainrio_editorial_analysis.md`: Relatório detalhado do DNA da marca.
-   `/output/blockchainrio_gemini_custom_instruction.md`: Prompt final para o Gemini.
-   `merge_data.py`: Script Python para consolidar dados extraídos de diferentes sessões.

## 🛠️ Tecnologias Utilizadas

-   **Python:** Processamento e manipulação de dados (JSON/CSV).
-   **Gemini Code Assist:** Automação da raspagem e análise qualitativa.
-   **Markdown:** Documentação e relatórios.

## ✍️ Exemplo de Estilo
> "Blockchain não é mais tendência. É a infraestrutura do novo mercado financeiro. No Smart Summit 2026, o Blockchain RIO lidera o debate..."

---
*Este projeto foi desenvolvido com foco em inteligência editorial para ecossistemas Web3.*
