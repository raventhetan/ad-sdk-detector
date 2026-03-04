# core/scanner.py
import os
import re
import json
import sys
import logging
from datetime import datetime
from database import AD_NETWORKS, MEDIATION_SIGNATURES, AD_FORMATS, BEHAVIOR_TRIGGERS

# Logging Setup
logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')
logger = logging.getLogger('Scanner-v6.1')

class Scanner:
    def __init__(self, package_name, workspace_dir):
        self.pkg = package_name
        self.workspace = workspace_dir
        self.results = {
            "package": package_name,
            "timestamp": datetime.now().isoformat(),
            "ad_networks": [],
            "mediation": {"detected": False, "platforms": [], "strategy": "unknown"},
            "ad_logic": {},
            "aggressiveness_score": 0,
            "evidence": {}
        }

    def run(self):
        logger.info(f"🚀 Запуск анализа для {self.pkg}...")
        
        # 1. Анализ рекламных сетей
        self._analyze_networks()
        
        # 2. Анализ медиации
        self._analyze_mediation()
        
        # 3. Анализ логики и форматов
        self._analyze_logic()
        
        # 4. Расчет агрессивности
        self._calculate_aggressiveness()
        
        return self.results

    def _get_log_content(self, filename):
        path = os.path.join(self.workspace, filename)
        if os.path.exists(path):
            with open(path, 'r', encoding='utf-8', errors='ignore') as f:
                return f.read()
        return ""

    def _analyze_networks(self):
        log_content = self._get_log_content("logcat.txt")
        manifest_content = self._get_log_content("manifest.xml")
        
        for name, patterns in AD_NETWORKS.items():
            detected = False
            method = ""
            version = "unknown"
            
            # Check Logcat
            if patterns['log_pattern'] and re.search(patterns['log_pattern'], log_content, re.I):
                detected = True
                method = "logcat"
                v_match = re.search(patterns['version_pattern'], log_content)
                if v_match: version = v_match.group(1)
            
            # Check Manifest
            elif patterns['manifest_pattern'] and re.search(patterns['manifest_pattern'], manifest_content, re.I):
                detected = True
                method = "manifest"
            
            if detected:
                self.results["ad_networks"].append({
                    "name": name,
                    "version": version,
                    "method": method
                })

    def _analyze_mediation(self):
        log_content = self._get_log_content("logcat.txt")
        for platform, data in MEDIATION_SIGNATURES.items():
            if re.search(data['sig'], log_content, re.I):
                # Проверка исключений
                if 'exclude' in data and re.search(data['exclude'], log_content, re.I):
                    continue
                # Проверка обязательных условий
                if 'required' in data and not re.search(data['required'], log_content, re.I):
                    continue
                
                self.results["mediation"]["detected"] = True
                self.results["mediation"]["platforms"].append(platform)
        
        # Определение стратегии
        if "Bidding" in log_content or "auction" in log_content.lower():
            self.results["mediation"]["strategy"] = "bidding_hybrid"
        elif "waterfall" in log_content.lower():
            self.results["mediation"]["strategy"] = "waterfall"

    def _analyze_logic(self):
        log_content = self._get_log_content("logcat.txt")
        for fmt, pattern in AD_FORMATS.items():
            matches = re.findall(pattern, log_content, re.I)
            if matches:
                triggers = [t for t, p in BEHAVIOR_TRIGGERS.items() if re.search(p, log_content, re.I)]
                self.results["ad_logic"][fmt] = {
                    "detected": True,
                    "references": len(matches),
                    "triggers": list(set(triggers))
                }

    def _calculate_aggressiveness(self):
        score = 0
        score += len(self.results["ad_networks"]) * 5
        score += len(self.results["ad_logic"]) * 10
        if self.results["mediation"]["detected"]: score += 20
        if "bidding_hybrid" in self.results["mediation"]["strategy"]: score += 15
        
        self.results["aggressiveness_score"] = min(score, 100)

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python3 scanner.py <package> <workspace_dir>")
        sys.exit(1)
    
    scanner = Scanner(sys.argv[1], sys.argv[2])
    report = scanner.run()
    
    output_path = os.path.join("reports", f"{sys.argv[1]}_report.json")
    with open(output_path, 'w') as f:
        json.dump(report, f, indent=2)
    print(f"✅ Report saved to {output_path}")
