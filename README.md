<!--
  Bien vu, vous lisez le code source : c'est déjà un bon réflexe d'analyste.
  FLAG : LEO{VIEW_SOURCE_OK}
  Envoyez-le-moi sur LinkedIn, j'aurai compris que vous êtes passé·e par ici.
-->

# Léo Benghiat · `DoubleGhosty`

**Cybersécurité défensive & infrastructure IT** · 3<sup>e</sup> année Bachelor Cybersécurité à l'[EPITA Paris](https://www.epita.fr/)

> 🔎 **Je recherche une alternance dès maintenant, ou un stage de 6 mois à partir de février 2027.**
> Île-de-France · permis B · [me contacter sur LinkedIn](https://www.linkedin.com/in/l%C3%A9o-benghiat-47662b332/)

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Léo_Benghiat-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/l%C3%A9o-benghiat-47662b332/)
[![EPITA](https://img.shields.io/badge/EPITA_Paris-Bachelor_Cybersécurité-5B2C83?style=for-the-badge)](https://www.epita.fr/)
[![Midnight CTF](https://img.shields.io/badge/Midnight_CTF_2025-20e_sur_365_équipes-C2410C?style=for-the-badge)](#-compétition)
[![Certifications](https://img.shields.io/badge/Certifications-portfolio-157F4A?style=for-the-badge)](https://github.com/DoubleGhosty/Certifications)

```text
┌─ INC-2027-02 ────────────────────────────────── SÉVÉRITÉ : ÉLEVÉE ─┐
│ Alerte   Un profil cybersécurité tente de rejoindre votre équipe.  │
│ Suspect  Léo Benghiat, autodidacte depuis l'âge de 11 ans          │
│ Preuves  1 jeu ressuscité · 20e/365 au Midnight CTF · 2 stages     │
│ Indice   un flag est caché dans ce profil : regardez sous le capot │
│ Action   recruter avant qu'il ne rejoigne une autre équipe         │
└────────────────────────────────────────────────────────────────────┘
```

---

### 🧪 Pièce à conviction n°1 : [Rayman Adventures Offline](https://github.com/DoubleGhosty/rayman-adventures-offline)

Le 26 juin 2023, l'éditeur de *Rayman Adventures* a éteint ses serveurs et le jeu mobile est devenu injouable. Je l'ai rendu de nouveau jouable, **sans internet ni compte** :

- **Reverse engineering** de la bibliothèque native Android (`libuaf.so`, ARM64) pour rediriger tous les appels réseau du jeu.
- **Serveur de jeu réécrit sans aucune documentation**, à partir du trafic observé, puis **embarqué dans l'application** (`127.0.0.1:18080`).
- Résultat : aventures, œufs, boutique, classements et 14 événements saisonniers par an fonctionnent de nouveau, entièrement sur le téléphone.

`Android` `ARM64` `analyse réseau` `Python` `Java`

---

### 🎯 Autres projets

| Projet | Domaine | Ce que ça fait | Stack |
| :--- | :--- | :--- | :--- |
| 🔐 **[SecretManager](https://github.com/DoubleGhosty/SecretManager)** | Cryptographie appliquée | Coffre-fort local durci pour secrets et identifiants : dérivation de clé Argon2id, protection DPAPI, chiffrement local | `C#` `.NET 8` `WPF` |
| ⚡ **[DataVortex-2](https://github.com/DoubleGhosty/DataVortex-2)** | Automatisation | Pipeline d'ingestion et d'archivage haute performance, client Telegram MTProto, sessions protégées par DPAPI | `C#` `.NET 8` |
| 🚀 **[ResellOs](https://github.com/DoubleGhosty/ResellOs)** | Web sécurisé | Plateforme SaaS d'automatisation : authentification et Row Level Security Postgres, paiements Stripe | `Next.js 16` `TypeScript` `Supabase` |
| 🛡️ **C2END** | SOC & détection | Simulateur de trafic C2 pour entraîner les analystes à écrire et tester des règles de détection réseau *(dépôt privé, démo sur demande)* | `Python` `FastAPI` `Docker` |

---

### 🏁 Compétition

**Midnight CTF 2025 : 20<sup>e</sup> sur 365 équipes** avec l'équipe EFREI BLACK, en compétition nationale (web, reverse, crypto).

---

### 💼 Expériences

- **Alexis Gabriel**, Nogent-sur-Marne · *Stagiaire cybersécurité & développement* · juin – juillet 2026<br>
  MVP complet d'une marketplace de seconde main (front, API REST Node.js/Express, MySQL), seul profil technique de l'équipe. Sécurité dès la conception : audit OWASP Top 10, scans OWASP ZAP, bcrypt, rate limiting, conformité RGPD, 38 tests.
- **Ordiweb** · *Stagiaire cybersécurité & support IT* · avril – juin 2025<br>
  Diagnostic matériel et logiciel sur postes Windows et Linux, déploiement de configurations, support utilisateurs, installation d'équipements sécurisés, suivi des tickets.

---

### 🧰 Compétences

```text
Défense          hardening Linux/Windows · détection d'anomalies · monitoring · EDR · audit & conformité
Offensif         Kali Linux · Metasploit · Burp Suite · Nmap · OWASP ZAP · reverse engineering
Infrastructure   diagnostic · installation de systèmes · réseaux TCP/IP · support · gestion de tickets
Cryptographie    Argon2id · DPAPI · AES / RSA · 2FA
Développement    Python · C# / .NET · C++ · TypeScript · PHP · SQL · API REST · Docker · Git
Langues          français (natif) · anglais C1 (TOEIC blanc 785)
```

---

### 🎓 Formation

- **EPITA Paris** · Bachelor Cybersécurité, 3<sup>e</sup> année · 2026 – 2027
- **EFREI Paris** · Bachelor Ingénierie & Cybersécurité, 1<sup>re</sup> et 2<sup>e</sup> années · 2024 – 2026
- **Baccalauréat STI2D**, mention assez bien · 2024

### 📜 Certifications et formations en ligne

Toutes les attestations sont dans [DoubleGhosty/Certifications](https://github.com/DoubleGhosty/Certifications).

- **Cisco Networking Academy** : Introduction to Cybersecurity, Ethical Hacker, Endpoint Security, Networking Basics, Linux Essentials, Python Essentials 1 & 2, C++ Essentials
- **Google Cybersecurity Certificate** · **IBM / ISC2 Cybersecurity Certificate** (Coursera)
- **Préparation au CEH** (Pearson, Coursera) · **Préparation au CompTIA CASP+ CAS-004** (Packt, Coursera)

---

<p align="center">
  <img src="https://github-readme-stats.vercel.app/api?username=DoubleGhosty&show_icons=true&theme=tokyonight&hide_border=true&count_private=true" alt="Statistiques GitHub" />
  <img src="https://github-readme-stats.vercel.app/api/top-langs/?username=DoubleGhosty&layout=compact&theme=tokyonight&hide_border=true" alt="Langages principaux" />
</p>
