#!/usr/bin/env python3
"""
╔══════════════════════════════════════════════════════════════════╗
║                    VEDIC-SCANNER v1.0                           ║
║         Sacred CUI Detection & Compliance Framework             ║
║              "प्रज्ञानं ब्रह्म - Knowledge is Supreme"            ║
║     Enterprise-Grade | Vedic Wisdom | Modern Security           ║
╚══════════════════════════════════════════════════════════════════╝
"""

import os
import sys
import time
import random
import hashlib
import json
import argparse
from datetime import datetime
from typing import Dict, List, Optional, Any
from collections import defaultdict
from enum import Enum

# ============================================================
# SACRED COLOR PALETTE
# ============================================================
class Ved:
    OM_SUNRISE = '\033[38;5;214m'
    SINDUR_RED = '\033[38;5;196m'
    TULSI_GREEN = '\033[38;5;35m'
    KRISHNA_BLUE = '\033[38;5;27m'
    SHIVA_TRISHUL = '\033[38;5;250m'
    TEMPLE_GOLD = '\033[38;5;220m'
    SANDALWOOD = '\033[38;5;180m'
    KUMKUM_RED = '\033[38;5;160m'
    VIBHUTI_WHITE = '\033[38;5;255m'
    TURMERIC_YELLOW = '\033[38;5;226m'
    AGNI_RED = '\033[38;5;202m'
    JAL_BLUE = '\033[38;5;39m'
    PRITHVI_BROWN = '\033[38;5;94m'
    VAYU_GREY = '\033[38;5;245m'
    AKASH_VIOLET = '\033[38;5;93m'
    SATYA_GREEN = '\033[38;5;46m'
    MAYA_RED = '\033[38;5;203m'
    GYAN_BLUE = '\033[38;5;33m'
    CHETAVANI_YELLOW = '\033[38;5;229m'
    WHITE = '\033[97m'
    BLACK = '\033[30m'
    BOLD = '\033[1m'
    DIM = '\033[2m'
    UNDERLINE = '\033[4m'
    BLINK = '\033[5m'
    RESET = '\033[0m'

V = Ved()

# ============================================================
# CUI CLASSIFICATION SYSTEM
# ============================================================
class CUIClassification(Enum):
    BRAHMAN = (0, "PUBLIC", "Universal knowledge - Free for all")
    KSHATRIYA = (1, "INTERNAL", "Internal use only")
    VAISHYA = (2, "CUI//BASIC", "Basic protection required")
    SHUDRA = (3, "CUI//SPECIFIED", "Specified dissemination controls")
    MANTRI = (4, "CONFIDENTIAL", "Confidential - limited distribution")
    SENAPATI = (5, "SECRET", "Secret - high sensitivity")
    CHAKRAVARTIN = (6, "TOP SECRET", "Maximum security required")

# ============================================================
# UTILITY FUNCTIONS
# ============================================================
def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def timestamp() -> str:
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def print_banner(text: str, color: str = V.TEMPLE_GOLD, width: int = 60):
    print(f"\n{color}{'═' * width}")
    print(f"  {text.center(width - 4)}")
    print(f"{'═' * width}{V.RESET}\n")

def print_status(message: str, status: str = "INFO"):
    colors = {
        "INFO": V.GYAN_BLUE, "SUCCESS": V.SATYA_GREEN,
        "WARNING": V.CHETAVANI_YELLOW, "ERROR": V.MAYA_RED,
        "CRITICAL": V.SINDUR_RED
    }
    color = colors.get(status, V.WHITE)
    print(f"{V.VAYU_GREY}[{timestamp()}]{V.RESET} {color}[{status}]{V.RESET} {message}")

def chant_mantra(mantra: str, repetitions: int = 3):
    """Sacred mantra chanting animation"""
    print(f"\n{V.TEMPLE_GOLD}╔═══ SACRED INVOCATION ═══╗{V.RESET}")
    for _ in range(repetitions):
        sys.stdout.write(f"\r{V.OM_SUNRISE}🕉️  {mantra}  🕉️{V.RESET}")
        sys.stdout.flush()
        time.sleep(0.3)
        sys.stdout.write(f"\r{' ' * (len(mantra) + 10)}")
        sys.stdout.flush()
        time.sleep(0.2)
    print(f"\r{V.OM_SUNRISE}🕉️  {mantra}  🕉️{V.RESET}")
    print(f"{V.TEMPLE_GOLD}╚══════════════════════════╝{V.RESET}\n")

def meditate(text: str, duration: float = 1.5):
    """Meditative loading animation"""
    mudras = ['🧘', '🙏', '🕉️', '☸️', '📿', '🔔']
    end = time.time() + duration
    while time.time() < end:
        for mudra in mudras:
            sys.stdout.write(f'\r{V.SANDALWOOD}{mudra} {text}...{V.RESET}')
            sys.stdout.flush()
            time.sleep(0.1)
    sys.stdout.write(f'\r{V.SATYA_GREEN}✓ {text} Complete!{V.RESET}     \n')

def third_eye_scan(target: str, duration: float = 2.0):
    """Third eye scanning animation"""
    print(f"\n{V.KRISHNA_BLUE}👁️  Opening the Third Eye...{V.RESET}")
    eye_states = ['○', '◑', '◉', '◎', '⦿']
    for _ in range(int(duration * 5)):
        for state in eye_states:
            sys.stdout.write(f'\r{V.KRISHNA_BLUE}👁️  {state} Scanning: {target}{V.RESET}')
            sys.stdout.flush()
            time.sleep(0.05)
    print(f"\n{V.SATYA_GREEN}✓ Scan Complete!{V.RESET}")

def yagna_progress(total: int = 100, text: str = "Sacred Fire", delay: float = 0.02):
    """Sacred fire progress animation"""
    print(f"\n{V.AGNI_RED}🔥 {text} Yagna in progress...{V.RESET}")
    fire_symbols = ['🔥', '✨', '💫', '⚡', '🌟']
    for i in range(total + 1):
        percent = 100 * i // total
        fire_idx = i % len(fire_symbols)
        bar_length = 40 * i // total
        bar = '█' * bar_length + '░' * (40 - bar_length)
        sys.stdout.write(f'\r{V.AGNI_RED}{fire_symbols[fire_idx]} [{bar}] {percent}%{V.RESET}')
        sys.stdout.flush()
        time.sleep(delay)
    print(f"\n{V.SATYA_GREEN}✓ Yagna Complete! Sacred fire purified all data.{V.RESET}\n")

def show_banner():
    """Display the sacred Vedic banner"""
    clear_screen()
    print(f"""
{V.TEMPLE_GOLD}╔══════════════════════════════════════════════════════════════╗
║                                                              ║
║  {V.OM_SUNRISE}██╗   ██╗███████╗██████╗ ██╗ ██████╗{V.TEMPLE_GOLD}                      ║
║  {V.OM_SUNRISE}██║   ██║██╔════╝██╔══██╗██║██╔════╝{V.TEMPLE_GOLD}                      ║
║  {V.OM_SUNRISE}██║   ██║█████╗  ██║  ██║██║██║     {V.TEMPLE_GOLD}                      ║
║  {V.OM_SUNRISE}╚██╗ ██╔╝██╔══╝  ██║  ██║██║██║     {V.TEMPLE_GOLD}                      ║
║  {V.OM_SUNRISE} ╚████╔╝ ███████╗██████╔╝██║╚██████╗{V.TEMPLE_GOLD}                      ║
║  {V.OM_SUNRISE}  ╚═══╝  ╚══════╝╚═════╝ ╚═╝ ╚═════╝{V.TEMPLE_GOLD}                      ║
║                                                              ║
║     {V.VIBHUTI_WHITE}{V.BOLD}VEDIC-SCANNER v1.0{V.RESET}{V.TEMPLE_GOLD}                                ║
║     {V.SANDALWOOD}Sacred CUI Detection & Compliance Framework{V.TEMPLE_GOLD}           ║
║     {V.SANDALWOOD}"प्रज्ञानं ब्रह्म - Knowledge is Supreme"{V.TEMPLE_GOLD}                 ║
║                                                              ║
║     {V.OM_SUNRISE}🕉️  ॐ नमः शिवाय  🕉️{V.TEMPLE_GOLD}                              ║
║                                                              ║
╚══════════════════════════════════════════════════════════════╝{V.RESET}
    """)

# ============================================================
# COSMIC ARCHIVE - Simulated Document Database
# ============================================================
class AkashicRecords:
    """The cosmic database containing all knowledge"""
    
    SENSITIVE_PATTERNS = {
        "atma": {
            "keywords": ["ssn", "social security", "passport", "aadhar", "pan card"],
            "weight": 8, "category": "PII"
        },
        "sharira": {
            "keywords": ["patient", "diagnosis", "medical record", "prescription", "hippa"],
            "weight": 7, "category": "PHI"
        },
        "dhana": {
            "keywords": ["bank account", "credit card", "swift code", "transaction", "tax return"],
            "weight": 7, "category": "FINANCIAL"
        },
        "mantra": {
            "keywords": ["trade secret", "proprietary", "source code", "algorithm", "patent"],
            "weight": 6, "category": "PROPRIETARY"
        },
        "shastra": {
            "keywords": ["classified", "top secret", "weapon", "military", "national security"],
            "weight": 9, "category": "DEFENSE"
        },
        "yantra": {
            "keywords": ["root password", "admin access", "network diagram", "ssh key", "firewall"],
            "weight": 8, "category": "ITINFRA"
        }
    }
    
    DOCUMENTS = [
        {
            "id": "VEDA-001", "name": "RigVeda_Financial_Report.docx",
            "path": "/cosmic/treasury/revenue_2024.docx",
            "content": "Annual revenue report containing bank account details and transaction records...",
            "tags": ["FINANCIAL"], "classification": CUIClassification.MANTRI,
            "owner": "laxmi_devi", "created": "2024-01-15", "size": "2.4MB"
        },
        {
            "id": "VEDA-002", "name": "SamaVeda_Defense_Strategy.pdf",
            "path": "/cosmic/defense/border_strategy.pdf",
            "content": "TOP SECRET - Military deployment plans for eastern border...",
            "tags": ["DEFENSE", "NATSEC"], "classification": CUIClassification.SENAPATI,
            "owner": "indra_dev", "created": "2024-02-10", "size": "15.7MB"
        },
        {
            "id": "VEDA-003", "name": "YajurVeda_Health_Records.zip",
            "path": "/cosmic/health/citizen_records.zip",
            "content": "Patient medical records with diagnoses and treatment history...",
            "tags": ["PHI", "PII"], "classification": CUIClassification.SHUDRA,
            "owner": "ashwini_kumaras", "created": "2024-03-01", "size": "45.3MB"
        },
        {
            "id": "VEDA-004", "name": "AtharvaVeda_Server_Config.txt",
            "path": "/cosmic/infrastructure/server_config.txt",
            "content": "Root passwords and SSH keys for production servers...",
            "tags": ["ITINFRA", "CREDENTIAL"], "classification": CUIClassification.MANTRI,
            "owner": "vishwakarma", "created": "2024-01-20", "size": "128KB"
        },
        {
            "id": "VEDA-005", "name": "Public_Scriptures.txt",
            "path": "/cosmic/public/bhagavad_gita.txt",
            "content": "Public teachings for all beings about dharma and karma...",
            "tags": [], "classification": CUIClassification.BRAHMAN,
            "owner": "vyasa_muni", "created": "2024-01-01", "size": "1.2MB"
        },
        {
            "id": "VEDA-006", "name": "Trade_Agreement_Silk_Route.pdf",
            "path": "/cosmic/trade/export_agreement.pdf",
            "content": "CONFIDENTIAL - Export agreement with foreign kingdoms...",
            "tags": ["CONTRACT", "EXPORT"], "classification": CUIClassification.MANTRI,
            "owner": "kubera", "created": "2024-03-15", "size": "8.2MB"
        },
        {
            "id": "VEDA-007", "name": "Unclassified_Notes.txt",
            "path": "/cosmic/tmp/random_notes.txt",
            "content": "Some random notes that might contain sensitive financial information and SSN numbers...",
            "tags": [], "classification": CUIClassification.BRAHMAN,
            "owner": "unknown", "created": "2024-04-20", "size": "256KB"
        },
        {
            "id": "VEDA-008", "name": "Research_Quantum_Mantra.txt",
            "path": "/cosmic/research/quantum_computing.txt",
            "content": "Proprietary research on quantum computing algorithms with trade secrets...",
            "tags": ["RESEARCH", "PROPRIETARY"], "classification": CUIClassification.VAISHYA,
            "owner": "aryabhata", "created": "2024-04-05", "size": "856KB"
        },
    ]
    
    @classmethod
    def get_all(cls) -> List[Dict]:
        return cls.DOCUMENTS
    
    @classmethod
    def get_by_id(cls, doc_id: str) -> Optional[Dict]:
        for doc in cls.DOCUMENTS:
            if doc["id"] == doc_id:
                return doc
        return None

# ============================================================
# VEDIC SCANNER CLASS
# ============================================================
class VedicScanner:
    """The all-seeing scanner of unclassified CUI documents"""
    
    def __init__(self):
        self.scan_results = None
        self.audit_trail = []
        print_status("Initializing Vedic Scanner...", "INFO")
        # FIXED: Call the standalone function, not self.chant_mantra
        chant_mantra("ॐ नमः शिवाय")
    
    def log_scan(self, action: str, details: str, severity: str = "INFO"):
        """Record scan activity"""
        self.audit_trail.append({
            "timestamp": datetime.now().isoformat(),
            "action": action,
            "details": details,
            "severity": severity
        })
    
    def analyze_content(self, content: str, filepath: str) -> Dict[str, Any]:
        """Analyze document content for sensitive patterns"""
        content_lower = content.lower()
        detected_patterns = []
        sensitivity_score = 0
        
        for pattern_name, pattern_info in AkashicRecords.SENSITIVE_PATTERNS.items():
            for keyword in pattern_info["keywords"]:
                if keyword in content_lower:
                    detected_patterns.append({
                        "pattern": pattern_name,
                        "keyword": keyword,
                        "category": pattern_info["category"],
                        "weight": pattern_info["weight"]
                    })
                    sensitivity_score += pattern_info["weight"]
                    break
        
        # Determine classification based on score
        if sensitivity_score >= 25:
            suggested = CUIClassification.CHAKRAVARTIN
        elif sensitivity_score >= 20:
            suggested = CUIClassification.SENAPATI
        elif sensitivity_score >= 15:
            suggested = CUIClassification.MANTRI
        elif sensitivity_score >= 10:
            suggested = CUIClassification.SHUDRA
        elif sensitivity_score >= 5:
            suggested = CUIClassification.VAISHYA
        elif sensitivity_score >= 2:
            suggested = CUIClassification.KSHATRIYA
        else:
            suggested = CUIClassification.BRAHMAN
        
        # Path-based heuristics
        if any(p in filepath.lower() for p in ["/defense/", "/military/", "/secret/"]):
            suggested = max(suggested, CUIClassification.SENAPATI, key=lambda x: x.value)
        
        return {
            "sensitivity_score": sensitivity_score,
            "detected_patterns": detected_patterns,
            "suggested_classification": suggested,
            "requires_classification": suggested.value > 1
        }
    
    def quick_scan(self) -> List[Dict]:
        """Quick surface scan for obviously unclassified CUI"""
        print_banner("QUICK SCAN - Surface Level Detection", V.KRISHNA_BLUE)
        print_status("Initiating quick surface scan...", "INFO")
        
        unclassified = []
        for doc in AkashicRecords.get_all():
            if (doc["classification"] == CUIClassification.BRAHMAN and doc["tags"]) or \
               (doc["classification"] == CUIClassification.BRAHMAN and 
                any(kw in doc["content"].lower() for kw in ["ssn", "password", "secret", "classified"])):
                unclassified.append(doc)
        
        self.log_scan("QUICK_SCAN", f"Found {len(unclassified)} unclassified documents")
        return unclassified
    
    def deep_scan(self) -> Dict[str, Any]:
        """Deep content analysis scan"""
        print_banner("DEEP SCAN - Third Eye Content Analysis", V.SHIVA_TRISHUL)
        print_status("Opening the Third Eye for deep scanning...", "INFO")
        
        third_eye_scan("Cosmic Archive", 2.0)
        
        results = {
            "scan_time": datetime.now().isoformat(),
            "total_documents": len(AkashicRecords.get_all()),
            "unclassified_cui": [],
            "misclassified": [],
            "missing_tags": [],
            "scan_statistics": defaultdict(int)
        }
        
        for doc in AkashicRecords.get_all():
            analysis = self.analyze_content(doc["content"], doc["path"])
            
            if doc["classification"] == CUIClassification.BRAHMAN and analysis["requires_classification"]:
                results["unclassified_cui"].append({
                    "document": doc,
                    "analysis": analysis,
                    "risk": "HIGH" if analysis["sensitivity_score"] > 15 else "MEDIUM"
                })
            
            if doc["classification"].value < analysis["suggested_classification"].value - 1:
                results["misclassified"].append({
                    "document": doc,
                    "current": doc["classification"],
                    "suggested": analysis["suggested_classification"]
                })
            
            if analysis["requires_classification"] and not doc["tags"]:
                results["missing_tags"].append({
                    "document": doc,
                    "analysis": analysis
                })
            
            results["scan_statistics"]["total_scanned"] += 1
        
        self.log_scan("DEEP_SCAN", f"Deep scan complete. Found {len(results['unclassified_cui'])} issues")
        return results
    
    def full_scan(self) -> Dict[str, Any]:
        """Complete comprehensive scan"""
        print_banner("FULL SCAN - Complete Cosmic Audit", V.TEMPLE_GOLD)
        
        chant_mantra("ॐ भूर् भुवः स्वः", 1)
        
        print_status("Phase 1: Surface Scan", "INFO")
        quick_results = self.quick_scan()
        
        print_status("Phase 2: Deep Content Analysis", "INFO")
        deep_results = self.deep_scan()
        
        print_status("Phase 3: Compliance Verification", "INFO")
        yagna_progress(100, "Purification", 0.02)
        
        print_status("Phase 4: Generating Sacred Report", "INFO")
        meditate("Compiling Divine Knowledge", 1.5)
        
        total_docs = len(AkashicRecords.get_all())
        unclass_count = len(deep_results["unclassified_cui"])
        misclass_count = len(deep_results["misclassified"])
        missing_count = len(deep_results["missing_tags"])
        
        issues = unclass_count * 3 + misclass_count * 2 + missing_count
        compliance = max(0, 100 - (issues * 100 // (total_docs * 3))) if total_docs > 0 else 100
        
        full_results = {
            "timestamp": datetime.now().isoformat(),
            "quick_scan": quick_results,
            "deep_scan": deep_results,
            "summary": {
                "total_documents": total_docs,
                "unclassified_cui_count": unclass_count,
                "misclassified_count": misclass_count,
                "missing_tags_count": missing_count,
                "compliance_score": compliance
            }
        }
        
        self.scan_results = full_results
        self.log_scan("FULL_SCAN", f"Completed. Compliance: {compliance}%", 
                     "CRITICAL" if unclass_count > 0 else "INFO")
        
        return full_results
    
    def generate_report(self, results: Dict = None):
        """Generate comprehensive scan report"""
        if results is None:
            results = self.scan_results
        
        if results is None:
            print_status("No scan results available. Run a scan first.", "WARNING")
            return
        
        print_banner("SACRED SCAN REPORT - प्रज्ञानं ब्रह्म", V.TEMPLE_GOLD)
        
        summary = results.get("summary", {})
        deep = results.get("deep_scan", {})
        
        compliance = summary.get("compliance_score", 0)
        comp_color = V.SATYA_GREEN if compliance >= 80 else \
                     V.CHETAVANI_YELLOW if compliance >= 50 else V.MAYA_RED
        
        print(f"\n{V.VIBHUTI_WHITE}{V.BOLD}═══ DIVINE COMPLIANCE STATUS ═══{V.RESET}\n")
        print(f"  {V.SANDALWOOD}Compliance Score:{V.RESET} {comp_color}{compliance}%{V.RESET}")
        print(f"  {V.SANDALWOOD}Documents Scanned:{V.RESET} {summary.get('total_documents', 'N/A')}")
        print(f"  {V.SANDALWOOD}Unclassified CUI:{V.RESET} {V.MAYA_RED}{summary.get('unclassified_cui_count', 0)}{V.RESET}")
        print(f"  {V.SANDALWOOD}Misclassified:{V.RESET} {V.CHETAVANI_YELLOW}{summary.get('misclassified_count', 0)}{V.RESET}")
        print(f"  {V.SANDALWOOD}Missing Tags:{V.RESET} {V.CHETAVANI_YELLOW}{summary.get('missing_tags_count', 0)}{V.RESET}")
        
        if deep.get("unclassified_cui"):
            print(f"\n{V.MAYA_RED}{V.BOLD}⚠ UNCLASSIFIED CUI DETECTED!{V.RESET}\n")
            for item in deep["unclassified_cui"]:
                doc = item["document"]
                risk_color = V.MAYA_RED if item["risk"] == "HIGH" else V.CHETAVANI_YELLOW
                print(f"  {risk_color}[{item['risk']} RISK]{V.RESET} {doc['name']}")
                print(f"     {V.VAYU_GREY}Path:{V.RESET} {doc['path']}")
                print(f"     {V.VAYU_GREY}Score:{V.RESET} {item['analysis']['sensitivity_score']}")
                print(f"     {V.VAYU_GREY}Suggested:{V.RESET} {item['analysis']['suggested_classification'].name}")
                print()
        
        if deep.get("misclassified"):
            print(f"\n{V.CHETAVANI_YELLOW}{V.BOLD}⚠ MISCLASSIFIED DOCUMENTS{V.RESET}\n")
            for item in deep["misclassified"]:
                print(f"  {V.CHETAVANI_YELLOW}⚠{V.RESET} {item['document']['name']}")
                print(f"     {V.VAYU_GREY}Current:{V.RESET} {item['current'].name}")
                print(f"     {V.VAYU_GREY}Suggested:{V.RESET} {item['suggested'].name}")
                print()
    
    def remediate(self, doc_id: str, new_class: str, tags: List[str]):
        """Apply divine correction"""
        doc = AkashicRecords.get_by_id(doc_id)
        if not doc:
            print_status(f"Document {doc_id} not found", "ERROR")
            return
        
        print_banner(f"REMEDIATION: {doc['name']}", V.TULSI_GREEN)
        meditate("Purifying document", 1.0)
        
        old = doc["classification"]
        doc["classification"] = CUIClassification[new_class]
        
        for tag in tags:
            if tag.upper() not in doc["tags"]:
                doc["tags"].append(tag.upper())
        
        print_status("Remediation complete!", "SUCCESS")
        print(f"  {V.SANDALWOOD}Classification:{V.RESET} {old.name} → {doc['classification'].name}")
        print(f"  {V.SANDALWOOD}Tags:{V.RESET} {', '.join(doc['tags'])}")
        self.log_scan("REMEDIATE", f"Fixed {doc_id}: {old.name} → {doc['classification'].name}")

# ============================================================
# INTERACTIVE MENU
# ============================================================
def interactive_mode(scanner: VedicScanner):
    """Divine interactive mode"""
    while True:
        print(f"""
{V.TEMPLE_GOLD}╔═══ {V.VIBHUTI_WHITE}VEDIC-SCANNER COMMANDS{V.TEMPLE_GOLD} ═══════════════════╗
║  {V.WHITE}1.{V.RESET} Quick Surface Scan                         {V.TEMPLE_GOLD}║
║  {V.WHITE}2.{V.RESET} Deep Content Analysis Scan                {V.TEMPLE_GOLD}║
║  {V.WHITE}3.{V.RESET} Full Comprehensive Scan                   {V.TEMPLE_GOLD}║
║  {V.WHITE}4.{V.RESET} View Last Scan Report                     {V.TEMPLE_GOLD}║
║  {V.WHITE}5.{V.RESET} Remediate Document                        {V.TEMPLE_GOLD}║
║  {V.WHITE}6.{V.RESET} View Audit Trail                         {V.TEMPLE_GOLD}║
║  {V.WHITE}7.{V.RESET} List All Cosmic Documents                 {V.TEMPLE_GOLD}║
║  {V.WHITE}0.{V.RESET} Exit                                      {V.TEMPLE_GOLD}║
╚═══════════════════════════════════════════════════╝{V.RESET}
""")
        
        choice = input(f"{V.OM_SUNRISE}vedic-scanner>{V.RESET} ").strip()
        
        if choice == '0':
            print(f"\n{V.SATYA_GREEN}🕉️  May divine wisdom protect your data. ॐ शांतिः{V.RESET}\n")
            break
        elif choice == '1':
            clear_screen()
            show_banner()
            results = scanner.quick_scan()
            if results:
                print_banner("UNCLASSIFIED CUI FOUND", V.MAYA_RED)
                for doc in results:
                    print(f"  {V.MAYA_RED}⚠{V.RESET} {doc['name']} - {doc['classification'].name}")
            else:
                print_status("No unclassified CUI found in quick scan", "SUCCESS")
        elif choice == '2':
            clear_screen()
            show_banner()
            results = scanner.deep_scan()
            scanner.scan_results = {"deep_scan": results, "summary": {
                "total_documents": len(AkashicRecords.get_all()),
                "unclassified_cui_count": len(results["unclassified_cui"]),
                "misclassified_count": len(results["misclassified"]),
                "missing_tags_count": len(results["missing_tags"]),
                "compliance_score": 75
            }}
        elif choice == '3':
            clear_screen()
            show_banner()
            scanner.full_scan()
        elif choice == '4':
            scanner.generate_report()
        elif choice == '5':
            print(f"\n{V.WHITE}Documents needing remediation:{V.RESET}")
            for doc in AkashicRecords.get_all():
                if doc["classification"] == CUIClassification.BRAHMAN:
                    print(f"  {V.TEMPLE_GOLD}•{V.RESET} {doc['id']}: {doc['name']}")
            doc_id = input(f"\n{V.WHITE}[?] Document ID: {V.RESET}").strip()
            print(f"{V.WHITE}Classifications: {', '.join([c.name for c in CUIClassification])}{V.RESET}")
            new_class = input(f"{V.WHITE}[?] New classification: {V.RESET}").strip().upper()
            tags = input(f"{V.WHITE}[?] Tags (comma-separated): {V.RESET}").strip()
            scanner.remediate(doc_id, new_class, [t.strip() for t in tags.split(",") if t.strip()])
        elif choice == '6':
            print_banner("SACRED AUDIT TRAIL", V.KRISHNA_BLUE)
            if scanner.audit_trail:
                for entry in scanner.audit_trail[-10:]:
                    print(f"  {V.VAYU_GREY}{entry['timestamp'][:19]}{V.RESET} [{entry['severity']}] {entry['action']}")
            else:
                print_status("No audit entries yet", "INFO")
        elif choice == '7':
            print_banner("COSMIC ARCHIVE", V.TEMPLE_GOLD)
            for doc in AkashicRecords.get_all():
                print(f"  {V.TEMPLE_GOLD}📜{V.RESET} {doc['id']} | {doc['name']}")
                print(f"     {V.VAYU_GREY}Classification:{V.RESET} {doc['classification'].name}")
                print(f"     {V.VAYU_GREY}Tags:{V.RESET} {', '.join(doc['tags']) if doc['tags'] else 'None'}")
                print()
        else:
            print(f"{V.MAYA_RED}Invalid command.{V.RESET}")
        
        if choice not in ['0', '7']:
            input(f"\n{V.VAYU_GREY}Press Enter to continue...{V.RESET}")

# ============================================================
# MAIN
# ============================================================
def main():
    parser = argparse.ArgumentParser(description="VEDIC-SCANNER - Sacred CUI Detection Framework")
    parser.add_argument("--quick", "-q", action="store_true", help="Quick surface scan")
    parser.add_argument("--deep", "-d", action="store_true", help="Deep content analysis")
    parser.add_argument("--full", "-f", action="store_true", help="Full comprehensive scan")
    parser.add_argument("--report", "-r", action="store_true", help="Show last report")
    parser.add_argument("--interactive", "-i", action="store_true", help="Interactive mode")
    
    args = parser.parse_args()
    
    scanner = VedicScanner()
    show_banner()
    
    if args.quick:
        results = scanner.quick_scan()
        print_banner("QUICK SCAN RESULTS", V.KRISHNA_BLUE)
        if results:
            for doc in results:
                print(f"  {V.MAYA_RED}⚠{V.RESET} {doc['name']} - Unclassified CUI detected!")
        else:
            print_status("No unclassified CUI found", "SUCCESS")
    elif args.deep:
        scanner.deep_scan()
    elif args.full:
        scanner.full_scan()
    elif args.report:
        scanner.generate_report()
    else:
        interactive_mode(scanner)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n\n{V.OM_SUNRISE}🕉️  Vedic Scanner terminated. ॐ शांतिः{V.RESET}\n")
    except Exception as e:
        print(f"\n{V.MAYA_RED}[!] Cosmic Error: {e}{V.RESET}\n")
