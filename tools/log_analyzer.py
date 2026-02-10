import re
import sys
from collections import Counter

def analyze_logs(file_path):
    """
    Analyse un fichier de logs pour identifier les erreurs fréquentes.
    Usage: python log_analyzer.py server.log
    """
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            logs = f.readlines()
            
        error_patterns = []
        status_codes = []
        
        print(f"📊 Analyse du fichier : {file_path}\n")
        
        for line in logs:
            # Détection des Codes HTTP 5xx
            if "HTTP/1.1 5" in line:
                status_code = re.search(r'HTTP/1.1 (5\d{2})', line)
                if status_code:
                    status_codes.append(status_code.group(1))
            
            # Détection des erreurs critiques
            if "CRITICAL" in line or "Exception" in line:
                # Capture simplifiée du message d'erreur
                error_msg = line.split("ERROR")[-1].strip() if "ERROR" in line else line.strip()
                error_patterns.append(error_msg[:80]) # On garde les 80 premiers caractères

        # Rapport
        print(f"🔴 Total Erreurs 5xx détectées : {len(status_codes)}")
        if status_codes:
            print(f"   Répartition : {Counter(status_codes)}")
            
        print(f"\n🐛 Top 5 des Exceptions fréquentes :")
        for err, count in Counter(error_patterns).most_common(5):
            print(f"   [{count}x] {err}...")
            
        print("\n✅ Analyse terminée.")

    except FileNotFoundError:
        print("❌ Erreur : Le fichier spécifié est introuvable.")
    except Exception as e:
        print(f"❌ Une erreur inattendue est survenue : {e}")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        analyze_logs(sys.argv[1])
    else:
        print("Usage: python log_analyzer.py <path_to_log_file>")
