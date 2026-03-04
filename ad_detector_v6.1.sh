#!/bin/bash
# Ad SDK Detector v6.1 (Hybrid Intelligence)
# Скрипт-оркестратор для сбора данных

# --- КОНФИГУРАЦИЯ ---
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
WORKSPACE="$SCRIPT_DIR/workspace"
REPORTS_DIR="$SCRIPT_DIR/reports"
AD_LOGS_DIR="$SCRIPT_DIR/logs"
ADB="adb"

# --- ФУНКЦИИ ---
setup_workspace() {
    echo "🧹 Очистка и подготовка рабочей директории..."
    rm -rf "$WORKSPACE"
    mkdir -p "$WORKSPACE" "$REPORTS_DIR" "$AD_LOGS_DIR"
}

check_environment() {
    echo "🔍 Проверка окружения..."
    
    # Проверка ADB
    if ! command -v $ADB &> /dev/null; then
        echo "❌ Ошибка: ADB (Android Debug Bridge) не найден в PATH"
        exit 1
    fi
    
    # Проверка Python 3
    if ! command -v python3 &> /dev/null; then
        echo "❌ Ошибка: Python 3 не установлен"
        exit 1
    fi

    # Проверка подключенных устройств
    local device=$($ADB devices | grep -v "List" | head -1 | awk '{print $1}')
    if [ -z "$device" ]; then
        echo "❌ Ошибка: Устройство или эмулятор не найдены через ADB. Подключите девайс."
        exit 1
    fi
    echo "✅ Устройство найдено: $device"
}

start_capture() {
    local pkg=$1
    echo "🚀 Запуск сбора данных для $pkg (мониторинг 120 сек)..."
    
    # Очистка старых логов на устройстве
    $ADB logcat -c
    
    # Запуск приложения через Monkey (имитирует нажатие на иконку)
    echo "→ Запуск приложения..."
    $ADB shell monkey -p "$pkg" -c android.intent.category.LAUNCHER 1 >/dev/null 2>&1
    
    # Сбор Logcat в фоновом режиме
    $ADB logcat > "$WORKSPACE/logcat.txt" &
    LOGCAT_PID=$!
    
    # Попытка извлечения манифеста (статический анализ)
    echo "→ Извлечение манифеста (Static Extraction)..."
    local apk_path=$($ADB shell pm path "$pkg" | head -1 | cut -d: -f2)
    if [ -n "$apk_path" ]; then
        $ADB pull "$apk_path" "$WORKSPACE/base.apk" >/dev/null 2>&1
        # Здесь можно добавить aapt для детального разбора, если он установлен
    fi
    
    echo "→ Мониторинг активности... Подождите 120 секунд."
    sleep 120
    
    # Остановка сбора логов
    kill $LOGCAT_PID
    echo "✅ Сбор данных завершен."
}

run_analysis() {
    local pkg=$1
    echo "🧠 Запуск аналитического движка (Python)..."
    python3 "$SCRIPT_DIR/core/scanner.py" "$pkg" "$WORKSPACE"
}

# --- ОСНОВНОЙ ЦИКЛ ---
main() {
    local package_name=$1
    if [ -z "$package_name" ]; then
        echo "Использование: ./ad_detector_v6.1.sh <имя_пакета>"
        echo "Пример: ./ad_detector_v6.1.sh com.android.chrome"
        exit 1
    fi

    setup_workspace
    check_environment
    start_capture "$package_name"
    run_analysis "$package_name"
    
    echo "🏁 Процесс завершен. Отчет сохранен в reports/${package_name}_report.json"
}

main "$@"
