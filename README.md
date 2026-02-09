# Taiwan Laundry Helper Agent (台灣洗衣小幫手) 🧺

A specialized Google ADK Agent that helps you decide if it's the right time to do laundry based on real-time weather conditions in Taiwan (or any city).

Uses **Gemini 2.5 Flash** (via `google-adk`) to reason about weather data from `wttr.in` and provide actionable advice.

---

## 🇹🇼 繁體中文說明

這是一個專門設計用來協助台灣使用者的 Google ADK 代理人。
它可以根據即時天氣狀況（降雨機率、濕度），判斷是否適合曬衣服。

### ✨ 功能特色
*   🔍 **即時查詢**: 輸入任何城市（例如：台北、高雄、台中），立即取得天氣狀況。
*   🧺 **曬衣建議**: 根據濕度與降雨機率，給出「非常適合」、「尚可」或「不適合」的建議。
*   🌧️ **雨天提醒**: 若有降雨，建議使用烘衣機或延後洗衣。
*   ⚡ **快速回應**: 使用 Google Gemini 模型，回應迅速且親切。

### 🚀 快速開始
1.  **設定 API 金鑰**: 
    你需要 Google AI Studio 的 API Key。
    ```bash
    export GOOGLE_API_KEY="your_api_key_here"
    ```

2.  **安裝依賴**:
    ```bash
    pip install -r requirements.txt
    ```

3.  **執行 Web 介面**:
    ```bash
    make dev
    # 或者直接執行
    adk web .
    ```

4.  **使用 Docker**:
    ```bash
    make build
    make run
    ```

---

## 🇺🇸 English Description

This is a specialized Google ADK Agent designed to assist users in Taiwan (and worldwide).
It checks real-time weather conditions (rain probability, humidity) to determine if it's suitable for outdoor laundry drying.

### ✨ Features
*   🔍 **Real-time Check**: Input any city (e.g., Taipei, Kaohsi, Taichung) to get instant weather status.
*   🧺 **Laundry Advice**: Provides recommendations ("Excellent", "Fair", "Not Suitable") based on humidity and rain.
*   🌧️ **Rain Alert**: Suggests using a dryer or delaying laundry if rain is detected.
*   ⚡ **Fast Response**: Powered by Google Gemini model for quick and friendly interactions.

### 🚀 Quick Start
1.  **Set API Key**: 
    You need an API Key from Google AI Studio.
    ```bash
    export GOOGLE_API_KEY="your_api_key_here"
    ```

2.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

3.  **Run Web UI**:
    ```bash
    make dev
    # Or directly run
    adk web .
    ```

4.  **Use Docker**:
    ```bash
    make build
    make run
    ```

## 🛠 Tech Stack
*   **SDK**: `google-adk`
*   **Model**: Google Gemini 2.5 Flash
*   **Runtime**: Python 3.11
*   **Weather Data**: `wttr.in` (No API Key required)

## 📂 Project Structure
*   `tw_laundry/`: Source code package.
    *   `agent.py`: Agent definition.
    *   `tools.py`: Weather checking logic.
    *   `main.py`: CLI entry point.
*   `Dockerfile`: Production container.
*   `Makefile`: Build commands.
