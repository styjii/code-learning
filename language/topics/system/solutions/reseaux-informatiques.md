<div align="center">

# Réseaux informatiques — Exercices corrigés

**Des fondamentaux au projet de synthèse : calculs, analyses, études de cas et travaux pratiques**

*Packet Tracer, Cisco IOS, Linux et Windows · Mis à jour en novembre 2026*

</div>

---

## Outils

| Ressource | Lien |
| --- | --- |
| Cours | [reseaux-informatiques](/language/system/reseaux-informatiques) |
| Exercices | [Énoncés de réseaux informatiques](/language/exercises/reseaux-informatiques) |

---

## Utiliser les corrections

Les corrections sont dans une page séparée des [énoncés](/language/exercises/reseaux-informatiques) afin de ne pas révéler les réponses par inadvertance. Elles suivent exactement la numérotation (`NN.k`), les onglets et les titres de parties des énoncés.

| Élément | Contenu |
| --- | --- |
| Raisonnement | La démarche suivie, avec les formules et les règles du cours |
| Calculs | Chaque étape chiffrée, pour pouvoir la refaire à la main |
| Explication technique | Le pourquoi de la réponse et les erreurs fréquentes |
| Configurations et sorties | Commandes complètes et résultats attendus pour les exercices pratiques |

> **Important.** Plusieurs exercices (diagnostic, conception) admettent plusieurs réponses correctes. La correction présente une solution de référence : une réponse différente est valable si elle est cohérente avec les données de l'énoncé.

> **Conseil.** Comparez votre démarche, pas seulement le résultat : en réseau, une bonne réponse obtenue par un mauvais raisonnement ne se reproduit pas sur un autre exemple.

---

# 01. Fondamentaux et modèles

*Corrections de la série 01 : Fondamentaux et modèles.*

## Partie A : questions de compréhension (débutant)

### Exercice 01.1 : vocabulaire

1. Un protocole est un ensemble de règles qui définit comment deux équipements échangent des données (format des messages, ordre des échanges, gestion des erreurs). Exemples : IP (adressage et acheminement), TCP (transport fiable), HTTP (web), DHCP.
2. Le **paquet** est l'unité de la couche réseau (en-tête IP et données) ; la **trame** est l'unité de la couche liaison (en-tête Ethernet, paquet, FCS). Le paquet est donc encapsulé dans la trame.
3. Un LAN couvre un site restreint (un bureau, un bâtiment) et appartient à une organisation, par exemple le réseau d'un étage. Un WAN relie des sites distants, souvent par des liaisons d'opérateurs : Internet, ou la liaison entre deux agences.
4. Une trame de broadcast est destinée à tous les équipements d'un même domaine de diffusion ; un routeur ne la retransmet pas, elle s'arrête donc à la limite du sous-réseau (ou du VLAN).
5. Un domaine de diffusion est l'ensemble des équipements qui reçoivent une trame de broadcast émise par l'un d'eux. Un switch sans VLAN n'en forme qu'un ; chaque VLAN et chaque interface de routeur en délimitent un.
6. Les flux web sont courts et irréguliers : un circuit dédié resterait inutilisé la plupart du temps. La commutation de paquets partage les liaisons entre tous les flux et permet de contourner une panne par un autre chemin.

### Exercice 01.2 : classer des réseaux selon l'étendue

| Situation | Type | Justification |
|---|---|---|
| Montre connectée et téléphone en Bluetooth | PAN | Quelques mètres autour d'une personne |
| Postes d'un bureau reliés à un switch | LAN | Un site, câblé |
| Wi-Fi d'un hôtel | WLAN | LAN en technologie sans fil |
| Campus d'une université dans une même ville | MAN | Étendue d'une ville |
| Siège de Lyon et agence de Montréal | WAN | Sites distants |
| Internet | WAN | Interconnexion mondiale |

### Exercice 01.3 : client-serveur ou pair à pair

1. **Client-serveur** : un serveur centralise les comptes et les fichiers, les postes sont clients.
2. **Pair à pair** : chaque machine est à la fois cliente et serveur, sans administration centralisée.
3. **Client-serveur** : le navigateur (client) interroge un serveur web.
4. **Pair à pair** : chaque participant télécharge et envoie des morceaux de fichier aux autres.

## Partie B : QCM (débutant)

### Exercice 01.4 : QCM sur les modèles et les adresses

| Question | Réponse | Explication |
|---|---|---|
| 1 | **b** | Un switch classique commute selon les adresses MAC : couche 2 |
| 2 | **c** | Segment pour TCP (datagramme pour UDP) |
| 3 | **b** | Le routage relève de la couche réseau (3) |
| 4 | **b** | Application, transport, internet, accès réseau |
| 5 | **b** | 6 octets hexadécimaux ; a) et d) sont des adresses IPv4 (d est invalide : 256 > 255), c) est une adresse IPv6 |
| 6 | **c** | Le routeur ne retransmet pas le broadcast ; un switch sans VLAN et un hub le diffusent |
| 7 | **b** | Le TTL est dans l'en-tête IP (couche 3) |
| 8 | **c** | L'étoile, autour de switchs |
| 9 | **c** | 5 x 4 / 2 = 10 liens |
| 10 | **b** | Les adresses MAC sont réécrites à chaque saut (voir l'exercice 01.9) |
| 11 | **b** | La gigue est la variation de la latence |
| 12 | **b** | 100 Mbit/s ÷ 8 = 12,5 Mo/s |

## Partie C : topologies (intermédiaire)

### Exercice 01.5 : compter les liens

**Formules.** Étoile : n liens (un par équipement vers le switch). Anneau : n liens (chaque nœud est relié à ses deux voisins, ce qui donne autant de liens que de nœuds). Maillage complet : chaque équipement est relié aux n - 1 autres, et chaque lien est compté deux fois, d'où n(n - 1) ÷ 2.

| n | Étoile | Anneau | Maillage complet |
|---|---|---|---|
| 6 | 6 | 6 | 6 x 5 ÷ 2 = **15** |
| 8 | 8 | 8 | 8 x 7 ÷ 2 = **28** |
| 12 | 12 | 12 | 12 x 11 ÷ 2 = **66** |

**Plus de 100 liens.** n = 14 donne 14 x 13 ÷ 2 = 91, n = 15 donne 15 x 14 ÷ 2 = 105. Il faut donc **15 équipements** : le nombre de liens croît comme le carré de n, d'où l'usage du maillage complet limité aux équipements critiques.

### Exercice 01.6 : analyser un schéma

1. Étoile étendue (topologie hiérarchique en arbre) : des étoiles reliées autour du switch central.
2. Pour toute l'agence : le **switch central** et le **routeur** (sans eux, plus de communication entre étages ni vers l'extérieur). Pour l'étage 1 seul : le switch de l'étage 1.
3. **1 domaine de diffusion** : tous les switchs sont dans le même VLAN et l'unique interface du routeur appartient à ce même domaine. Un broadcast émis par n'importe quel poste atteint tous les équipements.
4. Exemples : ajouter un second switch central relié aux deux switchs d'étage (avec STP ou agrégation de liens), doubler la liaison vers le routeur ou ajouter un second lien Internet de secours, installer un onduleur, segmenter en VLAN pour limiter l'impact d'un broadcast. (Toute amélioration cohérente est acceptée.)

## Partie D : modèles OSI et TCP/IP, encapsulation (intermédiaire)

### Exercice 01.7 : placer les éléments dans les couches

| Élément | Couche OSI | Couche TCP/IP |
|---|---|---|
| HTTP | 7 Application | Application |
| Adresse MAC | 2 Liaison de données | Accès réseau |
| Câble Cat6A | 1 Physique | Accès réseau |
| Port 443 | 4 Transport | Transport |
| Adresse IP | 3 Réseau | Internet |
| Trame Ethernet | 2 Liaison de données | Accès réseau |
| Routeur | 3 Réseau | Internet |
| Segment TCP | 4 Transport | Transport |
| Certificat TLS (présentation) | 6 Présentation | Application |
| ARP | 2/3 (entre liaison et réseau) | Accès réseau (selon la convention du cours) |
| Datagramme UDP | 4 Transport | Transport |
| Hub | 1 Physique | Accès réseau |

Les éléments « ARP » et « certificat TLS » sont ceux qui prêtent à discussion : ARP n'entre exactement ni dans la couche 2 ni dans la couche 3 ; TLS est placé en couche 6 ou 5 selon les auteurs.

### Exercice 01.8 : calculer la taille à chaque niveau

**Message de 1000 octets.**

1. Segment TCP : 1000 + 20 = **1020 octets**. Paquet IP : 1020 + 20 = **1040 octets**. Trame Ethernet : 14 + 1040 + 4 = **1058 octets**.
2. Occupation sur le fil : 1058 + 8 (préambule et SFD) + 12 (espace inter-trame) = **1078 octets**.
3. Rendement : 1000 ÷ 1078 = **92,8 %**.

**Message de 1 octet.**

1. Segment : 1 + 20 = 21 octets. Paquet : 21 + 20 = 41 octets.
2. Les données d'une trame Ethernet doivent faire au moins **46 octets** : 41 est trop court, la carte ajoute 5 octets de bourrage (padding). La trame fait 14 + 46 + 4 = **64 octets** (le minimum).
3. Sur le fil : 64 + 8 + 12 = **84 octets**.
4. Rendement : 1 ÷ 84 = **1,2 %**.

La comparaison illustre le coût des en-têtes : une conversation faite de très petits messages gaspille l'essentiel de la bande passante.

### Exercice 01.9 : trajet d'un paquet à travers deux routeurs

| Trame | MAC source | MAC destination | IP source | IP destination | TTL |
|---|---|---|---|---|---|
| 1 (PC1 vers R1) | `00:00:5e:00:53:0a` | `00:00:5e:00:53:01` | 192.168.1.10 | 172.16.0.50 | 64 |
| 2 (R1 vers R2) | `00:00:5e:00:53:02` | `00:00:5e:00:53:03` | 192.168.1.10 | 172.16.0.50 | 63 |
| 3 (R2 vers serveur) | `00:00:5e:00:53:04` | `00:00:5e:00:53:32` | 192.168.1.10 | 172.16.0.50 | 62 |

**Raisonnement.** PC1 constate que `172.16.0.50` n'est pas dans `192.168.1.0/24` : il envoie la trame à sa passerelle, R1 (MAC de l'interface LAN). Chaque routeur décrémente le TTL de 1, retire l'en-tête Ethernet reçu et en recrée un avec la MAC de sa propre interface de sortie comme source et la MAC du saut suivant comme destination. Les adresses IP ne changent jamais, faute de NAT.

### Exercice 01.10 : performances

1. Volume : 2 x 10^9 x 8 = 1,6 x 10^10 bits. Débit utile : 1 Gbit/s x 0,949 = 0,949 Gbit/s. Durée : 1,6 x 10^10 ÷ 0,949 x 10^9 = **environ 16,9 s** (16 s en théorie sans en-têtes).
2. 1500 x 8 = 12 000 bits ; 12 000 ÷ 10 x 10^6 = 1,2 x 10^-3 s, soit **1,2 ms**.
3. 100 x 10^6 bit/s x 0,040 s = 4 x 10^6 bits, soit 4 x 10^6 ÷ 8 = **500 000 octets** (500 ko) « en vol » sur la liaison.
4. La **gigue** (variation de la latence) : le débit est bon, mais les paquets arrivent à intervalles irréguliers, ce que la voix et la vidéo supportent mal.

## Partie E : analyse de situations (avancé)

### Exercice 01.11 : situer le problème dans une couche

| N° | Couche | Premier test |
|---|---|---|
| 1 | 1 Physique | Changer de cordon et de port, tester le câble, vérifier l'alimentation de l'équipement distant |
| 2 | 3 Réseau (possiblement 2) | Vérifier masque et passerelle (`ipconfig`, `ip addr`), puis le cache ARP (`arp -a`) : si la MAC de la passerelle manque, remonter à la couche 2 (VLAN, câble) |
| 3 | 6/7 (certificat) | Examiner le certificat (`openssl s_client`) : dates, nom, chaîne. Le réseau fonctionne, le problème est applicatif |
| 4 | 4 Transport | Sur le serveur, vérifier que le service écoute (`ss -ltn`) ; « refused » signifie que la machine répond avec un RST, donc ni coupure réseau ni filtrage silencieux |
| 5 | 2 Liaison | Vérifier la configuration du port de switch (`show vlan brief`, `show interfaces trunk`) |

### Exercice 01.12 : mini étude de cas

1. Il manque un **switch administrable** (compatible VLAN 802.1Q) et un équipement capable de **router et filtrer** entre deux réseaux (routeur ou pare-feu avec deux interfaces ou des sous-interfaces). Le switch actuel ne sait pas séparer les domaines de diffusion.
2. Architecture proposée :
   - un switch administrable de 16 ports ou plus, avec le VLAN 10 « Bureaux » (`192.168.10.0/24`) et le VLAN 20 « Comptabilité » (`192.168.20.0/24`) ;
   - un routeur ou pare-feu avec un lien trunk vers le switch (routage inter-VLAN par sous-interfaces) ;
   - un serveur DHCP par VLAN (sur le routeur ou le pare-feu) ;
   - des règles de filtrage : la comptabilité accède au NAS (placé dans un VLAN serveurs ou dans le VLAN 20 selon les besoins) et à Internet ; les autres VLAN n'accèdent pas au VLAN 20.
3. Schéma :

```mermaid
flowchart TB
    FW["Routeur ou pare-feu<br/>sous-interfaces VLAN 10 et VLAN 20"] -->|"trunk 802.1Q"| SW["Switch administrable"]
    FW --- NET["Internet"]
    SW -->|"VLAN 10"| P1["PC bureaux x6"]
    SW -->|"VLAN 10"| IMP["Imprimantes"]
    SW -->|"VLAN 20"| C1["PC comptabilité x3"]
    SW -->|"VLAN 20"| NAS["NAS"]
```

4. Le switch unique et le routeur restent des points de défaillance (prévoir des équipements de rechange, une sauvegarde de configuration, un onduleur). Le filtrage entre VLAN doit être testé : une règle trop permissive annule l'isolation voulue.

---

# 02. Ethernet et commutation

*Corrections de la série 02 : Ethernet et commutation.*

## Partie A : adresses MAC et trames (débutant)

### Exercice 02.1 : décoder des adresses MAC

On lit les deux bits de poids faible du premier octet : le bit I/G (le dernier : 0 unicast, 1 multicast ou broadcast) et le bit U/L (l'avant-dernier : 0 universelle, 1 locale).

| Adresse | Octet 1 (binaire) | Type | Portée |
|---|---|---|---|
| `00:1A:2B:3C:4D:5E` | `00` = 0000 0000 | Unicast (I/G = 0) | Universelle (U/L = 0) |
| `01:00:5E:00:00:05` | `01` = 0000 0001 | Multicast (I/G = 1), groupe IPv4 224.0.0.5 | Universelle (U/L = 0) |
| `3C:22:FB:10:20:30` | `3C` = 0011 1100 | Unicast | Universelle |
| `02:42:AC:11:00:02` | `02` = 0000 0010 | Unicast | Locale (U/L = 1) : adresse typique de conteneur |
| `33:33:00:00:00:01` | `33` = 0011 0011 | Multicast (IPv6 : tous les nœuds, `ff02::1`) | Locale (U/L = 1) |
| `FF:FF:FF:FF:FF:FF` | `FF` = 1111 1111 | Broadcast (cas particulier du multicast, tous les bits à 1) | Locale (U/L = 1) |

### Exercice 02.2 : tailles de trames

1. Trame : 6 + 6 + 2 + 1500 + 4 = **1518 octets**. Sur le fil : 1518 + 8 + 12 = **1538 octets**.
2. Un paquet de 30 octets est inférieur au minimum de 46 octets de données : 46 - 30 = **16 octets de bourrage**. Trame : 6 + 6 + 2 + 46 + 4 = **64 octets** (taille minimale).
3. L'étiquette 802.1Q ajoute 4 octets : 1518 + 4 = **1522 octets**.
4. 1500 ÷ 1538 = **97,5 %** (c'est l'efficacité de la couche Ethernet seule ; avec les en-têtes IP et TCP, l'efficacité applicative tombe à 94,9 %, voir l'exercice 01.10).

### Exercice 02.3 : standards Ethernet

| Désignation | Débit | Support | Distance maximale |
|---|---|---|---|
| 100BASE-TX | 100 Mbit/s | Paire torsadée Cat5 ou mieux (2 paires) | 100 m |
| 1000BASE-T | 1 Gbit/s | Paire torsadée Cat5e ou mieux (4 paires) | 100 m |
| 10GBASE-SR (OM3) | 10 Gbit/s | Fibre multimode OM3 | 300 m |
| 10GBASE-LR | 10 Gbit/s | Fibre monomode | 10 km |
| 1000BASE-LX | 1 Gbit/s | Fibre monomode (et multimode sur courte distance) | 5 km sur monomode |

### Exercice 02.4 : choisir le support

1. **Câble cuivre Cat6A (ou Cat6/Cat5e à 1 Gbit/s)** : le canal total (55 m permanent, plus les cordons de brassage, au plus 10 m) reste inférieur à 100 m.
2. **Fibre multimode OM3 ou OM4** avec modules 10GBASE-SR : 150 m est inférieur aux 300 m d'OM3 et bien au-delà des 100 m du cuivre. La fibre est de plus insensible aux différences de potentiel entre bâtiments et aux perturbations électromagnétiques.
3. **Fibre monomode** avec modules 10GBASE-LR (10 km) : 8 km dépasse toute solution multimode.
4. **Câble à attache directe (DAC) SFP+** de 1 m, ou cordon Cat6A si les ports sont en cuivre : économique, très courte distance.

## Partie B : commutation (intermédiaire)

### Exercice 02.5 : domaines de collision et de diffusion

Règle : un hub forme un seul domaine de collision ; un switch full-duplex crée un domaine de collision par lien ; chaque VLAN (ou interface de routeur) forme un domaine de diffusion.

| Réseau | Domaines de collision | Domaines de diffusion | Raisonnement |
|---|---|---|---|
| A | **24** | **1** | Un lien par poste ; un seul VLAN |
| B | **1** | **1** | Un hub répète tout vers tous les ports |
| C | **12** | **3** | Douze liaisons ; 3 VLAN séparés |
| D | **18** | **2** | 10 + 6 liaisons de postes, plus le lien SW1-SW2, plus le lien vers le routeur : 18 ; deux VLAN, le routage inter-VLAN passant par le routeur |

### Exercice 02.6 : apprentissage de la table MAC

| N° | Apprentissage | Décision | Ports de sortie |
|---|---|---|---|
| 1 | A = port 1 | B inconnue : inondation | 2, 3, 4 |
| 2 | B = port 2 | A connue sur le port 1 : transmission | 1 |
| 3 | C = port 3 | Broadcast : inondation | 1, 2, 4 |
| 4 | (A déjà connue) | C connue sur le port 3 | 3 |
| 5 | D = port 4 | B connue sur le port 2 | 2 |
| 6 | (C déjà connue) | Z inconnue : inondation | 1, 2, 4 |

Table finale :

| Adresse MAC | Port |
|---|---|
| A | 1 |
| B | 2 |
| C | 3 |
| D | 4 |

Remarque : un switch n'apprend que les adresses **sources**. Une trame vers un hôte inexistant (n° 6) est toujours inondée.

### Exercice 02.7 : lire une table MAC

1. L'hôte `0000.5e00.530a` est sur le port **Gi0/1**, dans le **VLAN 10**.
2. `Gi0/24` porte quatre adresses de deux VLAN : c'est un lien vers un autre équipement (switch ou routeur), probablement un **trunk** vers un autre switch ou le routeur, derrière lequel se trouvent ces hôtes.
3. `0000.5e00.5320` s'écrit `00:00:5e:00:53:20` (Linux) et `00-00-5E-00-53-20` (Windows).
4. `clear mac address-table dynamic` (Cisco IOS). Après un déplacement de câble, l'ancienne association peut rester jusqu'à la fin du vieillissement (300 s par défaut) : on la supprime pour accélérer la bascule, bien que le switch réapprenne l'adresse dès la première trame émise depuis le nouveau port.

### Exercice 02.8 : ARP en pratique

1. **Premier `ping` (vers `192.168.1.20`, même réseau)** : A émet une ARP Request en broadcast (MAC destination `FF:FF:FF:FF:FF:FF`) pour « qui possède `192.168.1.20` ? ». **Second `ping` (vers `10.0.0.5`)** : l'adresse est hors du réseau `192.168.1.0/24`, A doit joindre la passerelle : ARP Request en broadcast pour `192.168.1.1`.
2. Cache final : `192.168.1.20` associé à la MAC de ce poste, `192.168.1.1` associé à la MAC de la passerelle (et éventuellement l'entrée de diffusion).
3. ARP ne résout que des voisins directs. Pour `10.0.0.5`, la trame est adressée à la MAC de la passerelle, l'IP de destination restant `10.0.0.5`.
4. Aucune ARP Reply ne revient : l'entrée de la passerelle reste `INCOMPLETE` / `FAILED`. Le `ping` vers `10.0.0.5` échoue avec « Destination host unreachable » (message local), alors que le `ping` vers `192.168.1.20` fonctionne : c'est un symptôme typique d'une panne de passerelle.

## Partie C : diagnostic de couche 1 et 2 (avancé)

### Exercice 02.9 : duplex mismatch

1. **Duplex mismatch** : le poste est forcé en full-duplex, ce qui désactive l'auto-négociation de son côté ; le switch, resté en auto, ne reçoit pas les annonces et retombe en **half-duplex** (c'est ce qu'indique `Half-duplex, 100Mb/s`). Le côté half-duplex détecte des collisions que le côté full-duplex ne cherche pas à éviter. Les compteurs le confirment : des **late collisions** (collisions qui ne devraient pas exister sur un lien commuté) et des erreurs **CRC** (trames tronquées).
2. Corrections : (a) remettre le poste en **auto-négociation** (recommandé) ; (b) ou forcer 100 Mbit/s full-duplex **aux deux extrémités** (`speed 100` et `duplex full` sur le port), solution de repli pour du matériel ancien.
3. Linux : `ethtool eth0` (champs `Speed`, `Duplex`, `Auto-negotiation`). Windows : `Get-NetAdapter | Format-Table Name, LinkSpeed, FullDuplex`.

### Exercice 02.10 : tempête de diffusion

1. Le câble crée une **boucle de couche 2**. Une trame de broadcast (ou à destination inconnue) est inondée par le switch sur tous les ports, donc aussi sur les deux ports bouclés ; elle revient par l'autre port, est de nouveau inondée, et ainsi de suite. L'en-tête Ethernet n'a pas de TTL : rien ne l'arrête. Le nombre de copies croît exponentiellement, la bande passante et le processeur du switch sont saturés.
2. **Débrancher immédiatement le câble en trop**, puis vérifier que le trafic redevient normal (voyants, utilisation CPU). Si besoin, redémarrer le switch ou vider la table MAC.
3. Préventions : activer **STP/RSTP** sur tous les switchs ; **BPDU guard** et **PortFast** sur les ports d'accès ; limiter le broadcast par **storm-control** ; étiqueter les prises et interdire les raccordements non autorisés ; surveiller les journaux de bascule MAC (`MACFLAP`).

### Exercice 02.11 : budget PoE

1. Besoin maximal : 6 x 30 = 180 W ; 8 x 15,4 = 123,2 W ; 1 x 60 = 60 W. Total : 180 + 123,2 + 60 = **363,2 W**. Le budget de 370 W suffit, avec une marge de 6,8 W : très faible, et inférieure à un appareil 802.3af (15,4 W).
2. Besoin total : 363,2 + 60 = **423,2 W**, supérieur de 53,2 W au budget. Le switch refusera d'alimenter un ou plusieurs appareils (selon la priorité) ou les coupera. Solutions : switch avec budget plus élevé, second switch PoE, alimentation externe (injecteur) pour la caméra, remplacement par des équipements de moindre puissance. En pratique les appareils consomment moins que la puissance allouée, mais le budget se compte sur l'allocation (classe), sauf configuration spécifique.
3. `show power inline` (Cisco IOS) : budget total, puissance utilisée et restante par port.

---

# 03. IPv4 et sous-réseaux

*Corrections de la série 03 : IPv4 et sous-réseaux.*

## Partie A : bases du binaire et des masques (débutant)

### Exercice 03.1 : conversions binaire et décimal

**Méthode.** Les poids des bits d'un octet sont 128, 64, 32, 16, 8, 4, 2, 1.

1. 10 = 8 + 2 = `00001010` ; 172 = 128 + 32 + 8 + 4 = `10101100` ; 192 = 128 + 64 = `11000000` ; 224 = 128 + 64 + 32 = `11100000` ; 248 = 128 + 64 + 32 + 16 + 8 = `11111000`.
2. `11111111` = 255 ; `11111100` = 128 + 64 + 32 + 16 + 8 + 4 = 252 ; `10101000` = 128 + 32 + 8 = 168 ; `00001010` = 10.
3. 192 = `11000000`, 168 = `10101000`, 1 = `00000001`, 10 = `00001010` : **`11000000.10101000.00000001.00001010`**.
4. 11000000 = 192, 10101000 = 168, 00000001 = 1, 00001010 = 10 : **`192.168.1.10`**.

### Exercice 03.2 : masques, CIDR et masque générique

| Masque décimal | CIDR | Masque générique | Raisonnement |
|---|---|---|---|
| `255.255.255.192` | **/26** | `0.0.0.63` | 192 = `11000000` : 2 bits, 24 + 2 = 26 ; 255 - 192 = 63 |
| `255.255.255.248` | **/29** | `0.0.0.7` | 248 = `11111000` : 5 bits, 24 + 5 = 29 |
| `255.255.240.0` | **/20** | `0.0.15.255` | 240 = `11110000` : 4 bits, 16 + 4 = 20 |
| `255.255.254.0` | **/23** | `0.0.1.255` | 254 = `11111110` : 7 bits, 16 + 7 = 23 |
| `255.255.255.224` | /27 | `0.0.0.31` | 27 = 24 + 3 bits, 224 = `11100000` |
| `255.255.255.252` | /30 | `0.0.0.3` | 30 = 24 + 6 bits, 252 = `11111100` |
| `255.248.0.0` | /13 | `0.7.255.255` | 13 = 8 + 5 bits, 248 = `11111000` |

### Exercice 03.3 : taille des réseaux

Nombre d'adresses = 2^(32 - préfixe). Hôtes utilisables = adresses - 2 (adresse réseau et broadcast).

| Préfixe | Adresses | Hôtes utilisables |
|---|---|---|
| /24 | 256 | 254 |
| /25 | 128 | 126 |
| /26 | 64 | 62 |
| /27 | 32 | 30 |
| /28 | 16 | 14 |
| /29 | 8 | 6 |
| /30 | 4 | 2 |
| /31 | 2 | 2 (cas particulier) |
| /32 | 1 | 1 (cas particulier) |

**Cas particuliers.** Un **/31** n'a que deux adresses : selon la RFC 3021, il se prête aux liaisons point à point, les deux adresses servant d'hôtes (pas de réseau ni de broadcast). Un **/32** désigne une adresse unique : adresse de loopback d'un routeur, route vers un hôte précis. La formule « - 2 » ne s'applique donc pas à ces deux préfixes.

### Exercice 03.4 : classer des adresses

| Adresse | Catégorie | Justification |
|---|---|---|
| `10.4.5.6` | Privée | Plage `10.0.0.0/8` |
| `172.20.1.1` | Privée | Plage `172.16.0.0/12` (de 172.16 à 172.31) |
| `172.32.0.1` | **Publique** | 32 est hors de 16 à 31 |
| `192.168.300.1` | **Invalide** | 300 > 255 |
| `169.254.7.8` | Lien local (APIPA) | Plage `169.254.0.0/16` |
| `127.0.0.5` | Loopback | Plage `127.0.0.0/8` |
| `224.0.0.5` | Multicast | Plage `224.0.0.0/4` (ici groupe OSPF) |
| `100.64.3.2` | CGNAT | Plage `100.64.0.0/10` |
| `8.8.8.8` | Publique | Hors de toute plage réservée |
| `255.255.255.255` | Broadcast limité | Diffusion sur le réseau local |

## Partie B : calculs de réseaux et de sous-réseaux (intermédiaire)

### Exercice 03.5 : adresse réseau, broadcast, plage, hôtes

**Méthode générale.** On repère l'octet « intéressant » (celui où le masque n'est ni 255 ni 0). Le **saut** vaut 256 moins la valeur du masque dans cet octet. L'adresse réseau est le multiple du saut le plus proche, inférieur ou égal à la valeur de l'hôte ; le broadcast est l'adresse précédant le multiple suivant.

| Interface | Masque | Saut | Réseau | Broadcast | Plage utilisable | Hôtes |
|---|---|---|---|---|---|---|
| `192.168.1.77/26` | `255.255.255.192` | 64 (4e octet) | `192.168.1.64` | `192.168.1.127` | `192.168.1.65` à `192.168.1.126` | 62 |
| `172.16.45.200/20` | `255.255.240.0` | 16 (3e octet) | `172.16.32.0` | `172.16.47.255` | `172.16.32.1` à `172.16.47.254` | 4094 |
| `10.200.15.9/13` | `255.248.0.0` | 8 (2e octet) | `10.200.0.0` | `10.207.255.255` | `10.200.0.1` à `10.207.255.254` | 524 286 |
| `203.0.113.130/27` | `255.255.255.224` | 32 (4e octet) | `203.0.113.128` | `203.0.113.159` | `203.0.113.129` à `203.0.113.158` | 30 |
| `192.168.7.254/30` | `255.255.255.252` | 4 (4e octet) | `192.168.7.252` | `192.168.7.255` | `192.168.7.253` à `192.168.7.254` | 2 |

**Détail pour les deux cas les moins évidents.**

- `172.16.45.200/20` : le 3e octet vaut 45 et le saut 16. Les multiples de 16 sont 0, 16, 32, 48. Le plus proche en dessous de 45 est **32** ; le bloc suivant commence à 48, donc le broadcast a un 3e octet de 47 : `172.16.47.255`. Hôtes : 2^12 - 2 = 4094.
- `10.200.15.9/13` : le 2e octet vaut 200 et le saut 8 (256 - 248). 200 = 8 x 25 est un multiple de 8 : réseau `10.200.0.0`. Le bloc suivant commence à 208, le broadcast est donc `10.207.255.255`. Hôtes : 2^19 - 2 = 524 286.

### Exercice 03.6 : même réseau ou non ?

| Hôte 1 | Réseau 1 | Hôte 2 | Réseau 2 | Communication directe |
|---|---|---|---|---|
| `192.168.10.200/25` | `192.168.10.128/25` | `192.168.10.100/25` | `192.168.10.0/25` | **Non** : 200 est dans 128-255, 100 dans 0-127 |
| `10.1.19.5/20` | `10.1.16.0/20` | `10.1.30.200/20` | `10.1.16.0/20` | **Oui** : 19 et 30 sont dans le bloc 16-31 du 3e octet |
| `172.16.4.10/22` | `172.16.4.0/22` | `172.16.7.250/22` | `172.16.4.0/22` | **Oui** : saut 4, bloc 4-7 |
| `192.168.1.30/27` | `192.168.1.0/27` | `192.168.1.33/27` | `192.168.1.32/27` | **Non** : 30 est dans 0-31, 33 dans 32-63 |

### Exercice 03.7 : découpage en sous-réseaux de taille fixe

1. 8 = 2^3 : on emprunte **3 bits**, le préfixe devient /27, soit le masque `255.255.255.224`, saut de 32. Les 8 sous-réseaux sont `192.168.50.0`, `.32`, `.64`, `.96`, `.128`, `.160`, `.192`, `.224` (tous en /27). Le 3e sous-réseau est `192.168.50.64/27` : plage utilisable `192.168.50.65` à `192.168.50.94`, broadcast `192.168.50.95`.
2. 20 sous-réseaux au minimum : 2^4 = 16 est insuffisant, 2^5 = 32 convient. On emprunte **5 bits** : /16 + 5 = **/21** (`255.255.248.0`). On obtient **32 sous-réseaux** de 2^11 - 2 = **2046 hôtes**. Saut de 8 dans le 3e octet. Premiers : `172.16.0.0/21`, `172.16.8.0/21`, `172.16.16.0/21` ; dernier : `172.16.248.0/21`.
3. Passer de /8 à /16 emprunte 8 bits : 2^8 = **256 sous-réseaux**.

### Exercice 03.8 : agrégation de routes

1. **Oui** : les quatre réseaux sont contigus et alignés. En binaire, le 3e octet vaut `000000xx` pour 0 à 3 : les 22 premiers bits sont communs. Résumé : **`192.168.0.0/22`** (masque `255.255.252.0`).
2. **Non** : ces deux réseaux sont contigus mais **non alignés**. Un `/23` regroupe deux `/24` dont le premier a un 3e octet pair : `192.168.0.0/23` couvre les 3e octets 0 et 1, `192.168.2.0/23` couvre 2 et 3. Les réseaux 1 et 2 appartiennent donc à deux `/23` différents. Le seul résumé unique serait `192.168.0.0/22`, qui inclurait aussi `192.168.0.0/24` et `192.168.3.0/24`, des adresses non voulues. Il faut donc **deux routes**.
3. Le 2e octet vaut 8, 9, 10, 11 : `00001000` à `00001011`. Les 6 premiers bits (000010) sont communs : **`10.8.0.0/14`** (masque `255.252.0.0`), qui couvre 10.8.0.0 à 10.11.255.255, exactement les quatre réseaux.

### Exercice 03.9 : détecter les erreurs de configuration

| Cas | Problème | Correction |
|---|---|---|
| a | Le réseau de l'hôte est `192.168.1.128/26` (plage 129 à 190). La passerelle `192.168.1.1` n'y est pas | Utiliser une passerelle de `192.168.1.128/26` (par exemple `192.168.1.129`) |
| b | `192.168.1.64` est l'**adresse réseau** du bloc 64 à 127 | Choisir une adresse utilisable (65 à 126), par exemple `192.168.1.66` |
| c | `192.168.1.127` est l'**adresse de broadcast** du bloc | Choisir une adresse entre 65 et 126 |
| d | La passerelle `10.0.1.1` est dans `10.0.1.0/24`, un autre réseau que celui de l'hôte (`10.0.0.0/24`) | Passerelle dans `10.0.0.0/24`, par exemple `10.0.0.1` |
| e | Avec `/25`, `192.168.5.10` est dans `192.168.5.0/25` (0-127) et `192.168.5.140` dans `192.168.5.128/25` (128-255) : deux réseaux différents | Mettre le même masque `/24` ou placer les deux machines dans le même `/25`, ou ajouter un routeur |

> **À retenir.** Pour tout diagnostic d'adressage, la démarche est la même : calculer le réseau de l'hôte, vérifier que la passerelle appartient à ce réseau, puis vérifier que l'adresse n'est ni l'adresse réseau ni le broadcast.

## Partie C : VLSM et planification (avancé)

### Exercice 03.10 : plan VLSM d'une usine

**1. Préfixes minimaux.** On cherche le plus petit n tel que 2^n - 2 est supérieur ou égal au besoin.

| Besoin | n | Hôtes utilisables | Préfixe |
|---|---|---|---|
| 200 | 8 (254) | 254 | /24 |
| 100 | 7 (126) | 126 | /25 |
| 50 | 6 (62) | 62 | /26 |
| 25 | 5 (30) | 30 | /27 |
| 12 | 4 (14) | 14 | /28 |
| 2 (x 3) | 2 (2) | 2 | /30 |

**2. Vérification.** Adresses : 256 + 128 + 64 + 32 + 16 + 3 x 4 = 508. Le bloc `172.16.10.0/23` en contient 512 : le plan tient, avec 4 adresses de marge.

**3. Allocation, du plus grand au plus petit.**

| Sous-réseau | Réseau | Masque | Plage utilisable | Broadcast |
|---|---|---|---|---|
| Production | `172.16.10.0/24` | `255.255.255.0` | `172.16.10.1` à `172.16.10.254` | `172.16.10.255` |
| Bureaux | `172.16.11.0/25` | `255.255.255.128` | `172.16.11.1` à `172.16.11.126` | `172.16.11.127` |
| Serveurs | `172.16.11.128/26` | `255.255.255.192` | `172.16.11.129` à `172.16.11.190` | `172.16.11.191` |
| Wi-Fi invités | `172.16.11.192/27` | `255.255.255.224` | `172.16.11.193` à `172.16.11.222` | `172.16.11.223` |
| Administration | `172.16.11.224/28` | `255.255.255.240` | `172.16.11.225` à `172.16.11.238` | `172.16.11.239` |
| Liaison 1 | `172.16.11.240/30` | `255.255.255.252` | `172.16.11.241` à `172.16.11.242` | `172.16.11.243` |
| Liaison 2 | `172.16.11.244/30` | `255.255.255.252` | `172.16.11.245` à `172.16.11.246` | `172.16.11.247` |
| Liaison 3 | `172.16.11.248/30` | `255.255.255.252` | `172.16.11.249` à `172.16.11.250` | `172.16.11.251` |

Chaque bloc commence juste après la fin du précédent (la fin d'un bloc + 1 donne le début du suivant) et son début est un multiple de sa taille : c'est ce qui rend l'allocation valide.

**4. Reste libre.** `172.16.11.252/30` (4 adresses). C'est peu : aucune croissance n'est possible dans ce bloc. Un site réel demanderait un bloc `/22` ou une marge dans chaque sous-réseau.

### Exercice 03.11 : trouver le masque minimal

| Besoin | Calcul | Préfixe | Hôtes obtenus |
|---|---|---|---|
| (a) 1000 | 2^9 - 2 = 510 trop petit ; 2^10 - 2 = 1022 suffit | **/22** | 1022 |
| (b) 4000 | 2^11 - 2 = 2046 trop petit ; 2^12 - 2 = 4094 suffit | **/20** | 4094 |
| (c) 2 | 2^2 - 2 = 2 | **/30** (ou /31 pour un lien point à point) | 2 |
| (d) 500 | 2^8 - 2 = 254 trop petit ; 2^9 - 2 = 510 suffit | **/23** | 510 |

### Exercice 03.12 : dimensionner avec une marge de croissance

1. Hôtes à prévoir : 40 x 1,3 = **52** ; 90 x 1,3 = **117** ; 250 x 1,3 = **325**.
2. Préfixes : 52 hôtes demandent /26 (62) ; 117 hôtes demandent /25 (126) ; 325 hôtes demandent /23 (510). Allocation du plus grand au plus petit dans `10.50.0.0/22` :

| Site | Besoin | Réseau | Plage utilisable | Broadcast |
|---|---|---|---|---|
| Site 3 | 325 | `10.50.0.0/23` | `10.50.0.1` à `10.50.1.254` | `10.50.1.255` |
| Site 2 | 117 | `10.50.2.0/25` | `10.50.2.1` à `10.50.2.126` | `10.50.2.127` |
| Site 1 | 52 | `10.50.2.128/26` | `10.50.2.129` à `10.50.2.190` | `10.50.2.191` |

3. Reste libre : de `10.50.2.192` à `10.50.3.255`, soit `10.50.2.192/26` et `10.50.3.0/24` (320 adresses), disponibles pour un quatrième site.

### Exercice 03.13 : retrouver le sous-réseau d'un hôte

1. Passer de /16 à /20 emprunte 4 bits : 2^4 = **16 sous-réseaux**. Chacun comporte 2^12 = 4096 adresses (4094 hôtes).
2. Le saut dans le 3e octet vaut 256 - 240 = 16. Le sous-réseau est repéré par 77 ÷ 16 = 4,8, donc numéro **4** (numérotation depuis 0) : adresse réseau `10.20.64.0/20` (4 x 16 = 64). Plage utilisable : `10.20.64.1` à `10.20.79.254`. Broadcast : `10.20.79.255`.

### Exercice 03.14 : masque générique et liste de contrôle d'accès

1. Masque `/26` = `255.255.255.192` ; masque générique = 255 - masque = `0.0.0.63`. Ligne d'ACL : `permit tcp 192.168.20.64 0.0.0.63 host 192.168.30.20 eq 443`.
2. Le bloc couvre `192.168.20.64` à `192.168.20.127` (64 adresses).
3. Pour `/8` : `0.255.255.255`.

---

# 04. IPv6

*Corrections de la série 04 : IPv6.*

## Partie A : notation et types d'adresses (débutant)

### Exercice 04.1 : abréger et développer

1. Règles : supprimer les zéros de tête de chaque groupe ; remplacer **une seule** suite de groupes nuls consécutifs (la plus longue, la première en cas d'égalité) par `::`.
   - a) `2001:db8::ff00:42:8329`
   - b) `2001:db8::1:0:0:1` : deux suites de deux groupes nuls ; on abrège la première.
   - c) `fe80::202:b3ff:fe1e:8329`
   - d) `2001:db8:acad:1::5`
2. Développement :
   - a) `2001:0db8:0000:0000:0000:0000:0000:0001`
   - b) `2001:0db8:0000:000a:0000:0000:0000:0005`
   - c) `ff02:0000:0000:0000:0000:0000:0000:0002`
3. Parce que `::` ne peut apparaître qu'une fois : on ne saurait pas combien de groupes nuls remplace chacune des deux occurrences.

### Exercice 04.2 : classer des adresses

| Adresse | Type | Justification |
|---|---|---|
| `::1` | Loopback | Équivalent de 127.0.0.1 |
| `::` | Non spécifiée | Adresse source avant d'avoir une adresse |
| `fe80::1` | Lien local | Préfixe `fe80::/10` |
| `fd12:3456:789a:1::1` | Unique local (ULA) | Préfixe `fc00::/7` (en pratique `fd00::/8`) |
| `ff02::1` | Multicast | Tous les nœuds du lien |
| `2a01:e0a:1::5` | Global unicast | Préfixe `2000::/3` |
| `2001:db8:10::1` | Documentation | Préfixe `2001:db8::/32` (RFC 3849) |
| `ff02::1:ff10:2030` | Multicast nœud sollicité | Préfixe `ff02::1:ff00:0/104` |

## Partie B : plan d'adressage et auto-configuration (intermédiaire)

### Exercice 04.3 : plan d'adressage

1. Passer de /56 à /64 laisse 8 bits : 2^8 = **256 sous-réseaux**.
2. Plan :

| VLAN | Préfixe |
|---|---|
| 10 | `2001:db8:1a00:10::/64` |
| 20 | `2001:db8:1a00:20::/64` |
| 30 | `2001:db8:1a00:30::/64` |
| 40 | `2001:db8:1a00:40::/64` |
| 50 | `2001:db8:1a00:50::/64` |
| 60 | `2001:db8:1a00:60::/64` |
| 99 | `2001:db8:1a00:99::/64` |

3. **Non.** Un `/56` fixe les 56 premiers bits, c'est-à-dire les trois premiers groupes (48 bits) et l'octet de poids fort du quatrième. Le quatrième groupe doit donc s'écrire `00xx`. Or `100` (soit `0100`) a pour octet de poids fort `01` : il sort du bloc. Les valeurs valables vont de `0000` à `00ff`. Le VLAN 99 (`0099`) y est donc bien.
4. Un `/64` contient 2^64 adresses, soit environ 1,8 x 10^19. On ne cherche pas à les économiser : la longueur de 64 bits est requise par SLAAC et par de nombreuses fonctions. L'économie se fait au niveau du nombre de sous-réseaux, pas des adresses.
5. Deux pratiques courantes : **/127** (RFC 6164, deux adresses, évite certains problèmes d'attaque entre routeurs) ou **/64** (conforme à tout équipement, moins économe en table de routage).

### Exercice 04.4 : construire une adresse EUI-64

1. MAC `3C:22:FB:10:20:30`. On insère `ff:fe` au milieu : `3C:22:FB:FF:FE:10:20:30`. On inverse le bit U/L du premier octet : `3C` = `0011 1100` devient `0011 1110` = `3E`. Identifiant d'interface : `3e22:fbff:fe10:2030`.
2. Adresse lien local : `fe80::3e22:fbff:fe10:2030`. Adresse globale : `2001:db8:1a00:10:3e22:fbff:fe10:2030`.
3. Nœud sollicité : `ff02::1:ff` suivi des 24 derniers bits (`10:20:30`) : **`ff02::1:ff10:2030`**.
4. L'EUI-64 contient l'adresse MAC : n'importe quel serveur distant peut reconnaître la machine d'un réseau à l'autre et la suivre dans le temps. Les systèmes actuels utilisent des identifiants aléatoires stables ou temporaires (RFC 7217, RFC 8981).

### Exercice 04.5 : drapeaux d'un Router Advertisement

| Cas | Comportement |
|---|---|
| 1 (A = 1, M = 0, O = 0) | Adresse par **SLAAC** uniquement. Aucun DHCPv6 : le DNS doit être fourni autrement (option RDNSS du RA) ou saisi à la main |
| 2 (A = 1, M = 0, O = 1) | Adresse par **SLAAC** ; les autres paramètres (DNS, domaine) par **DHCPv6 sans état** |
| 3 (A = 0, M = 1, O = 0) | **Pas de SLAAC** (le préfixe n'est pas autonome) ; adresse et paramètres fournis par **DHCPv6 avec état** |

Dans tous les cas, la passerelle par défaut vient du RA lui-même.

### Exercice 04.6 : de ARP à NDP

| Fonction | IPv4 | IPv6 |
|---|---|---|
| Retrouver la MAC d'un voisin | ARP Request (broadcast) | Neighbor Solicitation (multicast de nœud sollicité) |
| Réponse à cette question | ARP Reply | Neighbor Advertisement |
| Découvrir un routeur | Configuration manuelle ou DHCP | Router Solicitation et Router Advertisement |
| Détecter un doublon d'adresse | ARP gratuit | DAD (Neighbor Solicitation vers sa propre adresse) |
| Message à tous les hôtes du lien | Broadcast | `ff02::1` |
| Message à tous les routeurs du lien | Pas d'équivalent direct | `ff02::2` |

## Partie C : diagnostic (avancé)

### Exercice 04.7 : lire des sorties

1. Première adresse (`...3e22:fbff:fe10:2030`) : adresse globale construite par SLAAC avec l'identifiant stable de l'interface, ici de forme EUI-64 ; la mention `mngtmpaddr` indique que le noyau génère les adresses temporaires à partir de ce préfixe. Deuxième (`temporary`) : adresse **temporaire** aléatoire. Troisième (`fe80::...`) : adresse **lien local**, créée dès le démarrage de l'interface.
2. Les routeurs envoient leurs Router Advertisement depuis leur adresse lien local. La passerelle d'un hôte est donc cette adresse, qui reste valide même si le préfixe global change. Elle est inutilisable sans l'interface de sortie.
3. `ping -6 fe80::1%eth0` (sous Linux) ou `ping -6 fe80::1%12` sous Windows (12 étant l'indice de l'interface). Le suffixe `%interface` est indispensable car l'adresse lien local n'est unique que sur un lien.
4. Les connexions sortantes utilisent par défaut l'adresse **temporaire** (`2001:db8:1a00:10:a1b2:c3d4:e5f6:1122`) : elle change régulièrement, ce qui empêche de suivre la machine par son identifiant d'interface.

### Exercice 04.8 : étude de cas : le site lent en double pile

1. Les navigateurs, quand un nom a une adresse IPv6 et IPv4, essaient IPv6 en premier (algorithme « Happy Eyeballs » : on tente IPv4 après un court délai). Si IPv6 est cassé, la tentative échoue ou attend, d'où une latence de plusieurs secondes avant le repli. Le `ping 8.8.8.8` en IPv4 fonctionne et masque le défaut.
2. La passerelle lien local répond (couche 2 et 3 locales saines), mais rien ne passe vers Internet : la panne est **au-delà de la passerelle**, côté routeur ou fournisseur. Causes possibles : le routeur annonce une route par défaut IPv6 sans avoir de connectivité IPv6 amont ; le routeur ne route pas le préfixe `2001:db8:1a00:10::/64` (route retour absente) ; le pare-feu bloque l'IPv6 sortante ; le préfixe délégué par le fournisseur n'est pas correctement configuré ; le MTU ou un tunnel dégradé.
3. Filtrer tout ICMPv6 est une erreur : NDP (découverte de voisins, routeurs) et la découverte du MTU reposent sur ICMPv6. Sans lui, les voisins ne se résolvent plus, les routes ne s'apprennent pas et les gros paquets disparaissent.
4. Démarche : (a) `ip -6 addr` : adresse globale présente ? (b) `ip -6 route` : route par défaut présente ? (c) `ping -6` de la passerelle lien local ; (d) `ping -6` d'une adresse externe (`2001:4860:4860::8888`) ; (e) `traceroute -6` pour situer le saut qui échoue, puis comparer avec un autre poste ou le routeur. En dernier recours, désactiver temporairement IPv6 sur le poste confirme le diagnostic, mais ne résout pas la cause.

### Exercice 04.9 : IPv6 sans NAT, donc sans protection ?

1. L'affirmation est **fausse**. Le NAT n'est pas un outil de sécurité : il traduit des adresses, il ne filtre pas volontairement. En IPv4 il bloque l'entrée par un effet de bord ; en IPv6, chaque hôte a une adresse globale routable, il est donc **joignable depuis Internet** si rien ne l'en empêche. Le filtrage doit être assuré explicitement par un **pare-feu à états**.
2. Politique : refuser par défaut le trafic entrant non sollicité, autoriser les réponses aux connexions sortantes (suivi d'état), n'ouvrir que les services publics nécessaires, filtrer les hôtes internes (imprimantes, objets). Messages ICMPv6 à laisser passer : « Packet Too Big » (type 2), « Destination Unreachable » (1), « Time Exceeded » (3), « Parameter Problem » (4), Echo Request/Reply (128/129) selon la politique, et les messages NDP (133 à 137) sur le lien local.

---

# 05. Protocoles et services

*Corrections de la série 05 : Protocoles et services.*

## Partie A : TCP, UDP et ports (débutant)

### Exercice 05.1 : protocoles et ports

| Protocole | Port(s) | Transport | Rôle |
|---|---|---|---|
| HTTP | 80 | TCP | Web non chiffré |
| HTTPS | 443 | TCP (UDP 443 pour HTTP/3) | Web chiffré par TLS |
| SSH | 22 | TCP | Administration distante chiffrée |
| DNS | 53 | UDP, et TCP (réponses volumineuses, transferts de zone) | Résolution de noms |
| DHCP | 67 (serveur) / 68 (client) | UDP | Attribution automatique d'adresses |
| SMTP (soumission) | 587 (465 en TLS implicite) | TCP | Envoi de courriel par un client |
| IMAPS | 993 | TCP | Consultation de la messagerie, chiffrée |
| NTP | 123 | UDP | Synchronisation de l'heure |
| SMB | 445 | TCP | Partage de fichiers Windows |
| RDP | 3389 | TCP (et UDP pour les flux d'affichage) | Bureau à distance |

### Exercice 05.2 : TCP ou UDP ?

| Usage | Choix | Justification |
|---|---|---|
| (a) Fichier de 2 Go | TCP | Il faut un transfert fiable, ordonné et complet |
| (b) Requête DNS | UDP | Échange court (une question, une réponse) ; l'application réessaie si besoin |
| (c) Voix sur IP | UDP (RTP) | Un paquet en retard est inutile ; la retransmission augmenterait la gigue |
| (d) SSH | TCP | Flux interactif fiable et ordonné |
| (e) Courriel | TCP | Aucun message ne doit se perdre |
| (f) Heure (NTP) | UDP | Messages courts ; la précision exige des délais peu variables |

### Exercice 05.3 : numéros de séquence et d'acquittement

Principe : l'acquittement vaut le numéro de séquence reçu plus le nombre d'octets de données reçus ; `SYN` et `FIN` comptent chacun pour 1.

| N° | Sens | Drapeaux | Seq | Ack | Données (octets) |
|---|---|---|---|---|---|
| 1 | Client vers serveur | SYN | 7000 | - | 0 |
| 2 | Serveur vers client | SYN, ACK | 12 000 | 7001 | 0 |
| 3 | Client vers serveur | ACK | 7001 | 12 001 | 0 |
| 4 | Client vers serveur | PSH, ACK | 7001 | 12 001 | 300 |
| 5 | Serveur vers client | ACK | 12 001 | 7301 | 0 |
| 6 | Serveur vers client | PSH, ACK | 12 001 | 7301 | 1200 |
| 7 | Client vers serveur | ACK | 7301 | 13 201 | 0 |
| 8 | Client vers serveur | FIN, ACK | 7301 | 13 201 | 0 |
| 9 | Serveur vers client | ACK | 13 201 | 7302 | 0 |
| 10 | Serveur vers client | FIN, ACK | 13 201 | 7302 | 0 |
| 11 | Client vers serveur | ACK | 7302 | 13 202 | 0 |

Vérifications : 7001 + 300 = 7301 ; 12 001 + 1200 = 13 201 ; le FIN du client (seq 7301) consomme un numéro, d'où l'acquittement 7302 ; le FIN du serveur (seq 13 201) donne l'acquittement 13 202.

## Partie B : analyse de captures et de protocoles (intermédiaire)

### Exercice 05.4 : lire une capture

1. Le serveur DNS `192.168.30.10` n'est pas dans le sous-réseau du poste (`192.168.10.0/24`, c'est-à-dire des adresses `192.168.10.x`). Le poste doit donc passer par sa passerelle : il a besoin de sa **MAC** et envoie l'ARP pour `192.168.10.1`. La réponse (paquet 2) donne `00:00:5e:00:53:01`.
2. Source **49 822** : port éphémère choisi par le client. Destination **53** : port bien connu du DNS.
3. Les paquets **5** (SYN), **6** (SYN, ACK) et **7** (ACK).
4. Requête HTTP : champ `length` = **100 octets** ; numéros de séquence 2001:2101, soit 2101 - 2001 = 100. Réponse : `length` = **1400 octets** ; 10 401 - 9001 = 1400.
5. `ack 2101` (paquet 9) : le serveur a reçu les octets 2001 à 2100, le prochain octet attendu est 2101. `ack 10402` (paquet 14) : le FIN du serveur (seq 10 401) consomme un numéro de séquence, le client acquitte donc 10 401 + 1.
6. Le **client** ferme le premier (paquet 12, `F.`). La fermeture est **normale** : FIN, ACK, FIN, ACK, chaque sens du flux étant fermé séparément (ici l'ACK du paquet 12 est fusionné avec la réponse du serveur, car le paquet 13 porte à la fois l'acquittement et le FIN).
7. **14 paquets**. La résolution de nom DNS occupe 2 paquets (3 et 4) ; les paquets 1 et 2 sont de la résolution d'adresse MAC (ARP, couche 2) et non de la résolution de nom.

### Exercice 05.5 : DNS : enregistrements et résolution

1. **`192.168.30.21`**. Le client interroge son résolveur (ici `ns1`). Celui-ci trouve que `www` est un alias (CNAME) de `srv-web.entreprise.local`, cherche ensuite l'enregistrement A de `srv-web` (`192.168.30.21`) et renvoie la chaîne CNAME et A. Le client ouvre la connexion vers cette adresse.
2. Le serveur de messagerie est `mail.entreprise.local` (`192.168.30.25`), de priorité **10**. Plus la valeur est basse, plus le serveur est prioritaire ; avec plusieurs MX, on essaie d'abord le plus petit.
3. Dans la zone inverse `30.168.192.in-addr.arpa` : `21 IN PTR srv-web.entreprise.local.`, c'est-à-dire le nom `21.30.168.192.in-addr.arpa`. Les octets de l'adresse sont écrits en ordre inverse.
4. Dans un enregistrement **TXT** du domaine.
5. Les résolveurs et les postes **mettent en cache** la réponse pendant le TTL (3600 s = 1 h) : un cache rempli à 9 h 50 reste valable jusqu'à 10 h 50. Le système d'exploitation et le navigateur ont leur propre cache. Avant une migration, il faut **abaisser le TTL** (par exemple à 300 s) au moins une durée d'ancien TTL à l'avance, faire le changement, puis remonter le TTL.
6. Dans une requête **récursive**, le client demande au résolveur de rendre la réponse finale. Dans une requête **itérative**, le serveur interrogé renvoie la réponse s'il l'a, ou sinon un renvoi (référence) vers un autre serveur, que le demandeur doit interroger lui-même. Un poste fait une requête récursive ; le résolveur fait des requêtes itératives vers la racine, le TLD et le serveur autoritaire.

### Exercice 05.6 : DHCP : échanges et bail

1. Échange DORA :

| Message | IP source | IP destination | Ports | Diffusion |
|---|---|---|---|---|
| DISCOVER | 0.0.0.0 | 255.255.255.255 | 68 vers 67 | Broadcast |
| OFFER | IP du serveur | Broadcast ou unicast vers l'adresse proposée, selon le drapeau du client | 67 vers 68 | Broadcast ou unicast |
| REQUEST | 0.0.0.0 | 255.255.255.255 | 68 vers 67 | Broadcast (les autres serveurs apprennent que leur offre est refusée) |
| ACK | IP du serveur | Broadcast ou unicast | 67 vers 68 | Broadcast ou unicast |

2. Bail de 8 h : **T1 = 50 % = 4 h** (renouvellement en unicast auprès du serveur), **T2 = 87,5 % = 7 h** (rebinding en broadcast auprès de n'importe quel serveur). À 8 h l'adresse expire et le client recommence par DISCOVER.
3. De `.100` à `.200` inclus : 200 - 100 + 1 = **101 adresses**, donc 101 clients simultanés.
4. Avec 120 appareils par jour et un bail de 8 h, les adresses d'appareils partis restent réservées jusqu'à l'expiration du bail : le pool s'épuise. Les nouveaux arrivants ne reçoivent plus d'adresse et se configurent en APIPA (`169.254.x.y`). Solutions : élargir la plage (par exemple `.50` à `.250`, soit 201 adresses) ou le sous-réseau (`/23`), **raccourcir le bail** pour les réseaux à rotation élevée (1 à 2 h pour des invités), garder les adresses basses pour les réservations et les adresses statiques.
5. Il faut un **relais DHCP** (`ip helper-address` avec l'adresse du serveur, sur l'interface du routeur du VLAN 10). Le DISCOVER est un broadcast, que le routeur ne transmet pas : le relais le transforme en unicast vers le serveur et indique le réseau du client (champ `giaddr`), pour que le serveur choisisse la bonne plage.

## Partie C : HTTP, TLS, SSH, ICMP (intermédiaire à avancé)

### Exercice 05.7 : HTTP et TLS

1. 200 : (b) ; 301 : (c) ; 401 : (e) ; 403 : (f) ; 404 : (a) ; 500 : (g) ; 503 : (d).
2. Ordre : **(c)** résolution DNS ; **(d)** poignée de main TCP ; **(f)** ClientHello ; **(a)** ServerHello et certificat ; **(e)** vérification du certificat ; **(b)** requête `GET` chiffrée.
3. Non, ce n'est pas une panne de réseau : le chemin et le port fonctionnent, c'est le certificat (couche 6/7) qui est périmé. Commandes : `openssl s_client -connect srv:443 -servername srv </dev/null | openssl x509 -noout -dates` ou `curl -v https://srv`. La solution est de renouveler le certificat.
4. HTTP/1.1 utilise TCP, une requête à la fois par connexion. HTTP/2 utilise TCP et TLS, et multiplexe plusieurs requêtes sur une connexion. HTTP/3 utilise QUIC, sur UDP : la perte d'un paquet ne bloque plus les autres flux.

### Exercice 05.8 : ICMP, ping et traceroute

1. Les TTL de départ usuels sont 64 (Linux) et 128 (Windows) : `64 - 62 = 2` et `128 - 126 = 2`, soit **2 routeurs** dans les deux cas (sur le chemin de retour, puisque le TTL lu est celui du paquet de réponse).
2. Le saut 3 n'a pas répondu aux sondes (message ICMP Time Exceeded filtré ou limité en débit). Le trafic n'est **pas bloqué** : le saut 4 répond, ce qui montre que les paquets traversent le saut 3.
3. `traceroute` exploite **ICMP Time Exceeded** (type 11). Linux envoie par défaut des **datagrammes UDP** vers des ports élevés (et reçoit un « Port Unreachable » de la destination) ; Windows (`tracert`) envoie des **Echo Request ICMP**.
4. Un équipement (pare-feu du serveur ou du réseau) bloque les Echo Request mais autorise TCP 443. Un `ping` qui échoue ne prouve donc pas que le service est en panne.

### Exercice 05.9 : SSH

1. Commandes :

```bash
ssh-keygen -t ed25519 -C "alice@atlas"
ssh-copy-id alice@192.168.30.20
ssh alice@192.168.30.20
```

2. Deux explications : (a) le serveur a été **réinstallé** ou sa clé d'hôte a changé (cas légitime) ; (b) quelqu'un se fait **passer pour le serveur** (attaque de l'homme du milieu, ou redirection d'adresse). L'utilisateur ne doit pas ignorer l'avertissement : il vérifie l'empreinte de la nouvelle clé auprès de l'administrateur par un autre canal. Si le changement est légitime : `ssh-keygen -R 192.168.30.20` supprime l'ancienne entrée de `known_hosts`, puis il se reconnecte en contrôlant l'empreinte.
3. `ssh -N -L 8080:srv-web:80 alice@192.168.99.10`. Le port 8080 du poste est relié, à travers le bastion, au port 80 de `srv-web`. L'option `-N` évite d'ouvrir un shell.
4. Une clé privée de 256 bits ne se devine pas et ne circule jamais sur le réseau ; un mot de passe peut être deviné par force brute, réutilisé ou volé. L'authentification par clé permet aussi de désactiver complètement les mots de passe sur le serveur (`PasswordAuthentication no`).

## Partie D : étude de cas (avancé)

### Exercice 05.10 : diagnostic de service web

| Poste | Couche | Cause probable | Vérification suivante |
|---|---|---|---|
| 1 | 7 (DNS) | Le nom n'est pas résolu : mauvais serveur DNS configuré, enregistrement absent, suffixe DNS manquant | `ipconfig /all` (serveur DNS), `nslookup intranet.entreprise.local 192.168.30.10` ; sur le serveur DNS, vérifier la zone |
| 2 | 4 (service) | La machine répond (réseau sain) mais rien n'écoute sur le port 443 : service arrêté ou mal lié, ou pare-feu local en `REJECT` | Sur le serveur : `systemctl status nginx`, `ss -ltn` (le port 443 doit apparaître en écoute), règles du pare-feu |
| 3 | 6 (certificat) | Le service répond mais le certificat est expiré | `openssl x509 -noout -dates` puis renouveler le certificat |
| 4 | 3 ou 2 (accessibilité) | Ni le ping ni le port ne passent : route, VLAN, pare-feu, passerelle ou hôte éteint, spécifique à ce poste | `arp -a`, `tracert`, vérifier la passerelle et le VLAN du poste ; comparer avec un autre poste du même VLAN |

**Test le plus trompeur.** Les postes 2 et 3 : un `ping` qui répond rassure et pousse à croire que « le réseau fonctionne », alors que l'application est en cause. Un `ping` valide uniquement les couches 1 à 3.

**Remarque d'analyse.** Les postes 2 et 3 visent la même adresse et le même port, avec des résultats contradictoires (refusé contre connexion établie). Soit les tests n'ont pas été faits au même moment (le service a été redémarré entre-temps), soit plusieurs serveurs répondent derrière cette adresse (répartiteur de charge). C'est une raison de coordonner les tests et d'horodater chaque résultat dans un incident.

---

# 06. VLAN, routage et NAT

*Corrections de la série 06 : VLAN, routage et NAT.*

## Partie A : VLAN et routage inter-VLAN (débutant à intermédiaire)

### Exercice 06.1 : questions sur les VLAN

1. Un VLAN est un réseau local **virtuel** : il découpe logiquement un switch (ou un ensemble de switchs) en plusieurs domaines de diffusion indépendants. Il isole les flux (sécurité), limite l'étendue des broadcasts (performance) et permet de regrouper les machines par fonction plutôt que par position physique.
2. Un port **access** appartient à un seul VLAN et ne transporte que des trames sans étiquette (il sert aux postes, serveurs, imprimantes). Un port **trunk** transporte plusieurs VLAN sur un même lien en étiquetant les trames, et relie des switchs ou un switch à un routeur.
3. L'étiquette **802.1Q** de **4 octets** insérée dans la trame ; elle contient un identifiant de VLAN de 12 bits (**1 à 4094** utilisables, 0 et 4095 sont réservés) et 3 bits de priorité.
4. **Non** : deux VLAN sont deux domaines de diffusion et deux sous-réseaux distincts. Il faut un équipement de couche 3 (routeur ou switch de niveau 3) pour passer de l'un à l'autre.
5. Le VLAN natif est celui dont les trames circulent **sans étiquette** sur le trunk. Le laisser à 1 expose le trafic de gestion et facilite des attaques par saut de VLAN (double étiquetage). On le place sur un VLAN inutilisé (par exemple 999) et on l'aligne des deux côtés.

### Exercice 06.2 : configurer le switch

```text
sw1(config)# vlan 10
sw1(config-vlan)# name Postes
sw1(config-vlan)# vlan 20
sw1(config-vlan)# name Compta
sw1(config-vlan)# vlan 30
sw1(config-vlan)# name Serveurs
sw1(config-vlan)# exit

sw1(config)# interface range GigabitEthernet0/1 - 12
sw1(config-if-range)# switchport mode access
sw1(config-if-range)# switchport access vlan 10
sw1(config-if-range)# exit
sw1(config)# interface range GigabitEthernet0/13 - 18
sw1(config-if-range)# switchport mode access
sw1(config-if-range)# switchport access vlan 20
sw1(config-if-range)# exit
sw1(config)# interface range GigabitEthernet0/19 - 22
sw1(config-if-range)# switchport mode access
sw1(config-if-range)# switchport access vlan 30
sw1(config-if-range)# exit

sw1(config)# interface GigabitEthernet0/24
sw1(config-if)# switchport mode trunk
sw1(config-if)# switchport trunk native vlan 999
sw1(config-if)# switchport trunk allowed vlan 10,20,30
sw1(config-if)# exit

sw1(config)# interface GigabitEthernet0/23
sw1(config-if)# shutdown
```

Remarques : sur certains modèles, `switchport trunk encapsulation dot1q` doit précéder `switchport mode trunk`. Le VLAN 999 doit exister (ou être créé) et n'a aucun port d'accès. Vérifications : `show vlan brief`, `show interfaces trunk`.

### Exercice 06.3 : configurer le routeur « on a stick »

1. Configuration :

```text
rb-gw(config)# interface GigabitEthernet0/0
rb-gw(config-if)# no shutdown
rb-gw(config-if)# exit
rb-gw(config)# interface GigabitEthernet0/0.10
rb-gw(config-subif)# encapsulation dot1Q 10
rb-gw(config-subif)# ip address 192.168.10.1 255.255.255.0
rb-gw(config-subif)# ip helper-address 192.168.30.10
rb-gw(config-subif)# exit
rb-gw(config)# interface GigabitEthernet0/0.20
rb-gw(config-subif)# encapsulation dot1Q 20
rb-gw(config-subif)# ip address 192.168.20.1 255.255.255.0
rb-gw(config-subif)# ip helper-address 192.168.30.10
rb-gw(config-subif)# exit
rb-gw(config)# interface GigabitEthernet0/0.30
rb-gw(config-subif)# encapsulation dot1Q 30
rb-gw(config-subif)# ip address 192.168.30.1 255.255.255.0
```

L'interface physique n'a pas d'adresse IP ; chaque sous-interface est la passerelle de son VLAN. Aucune aide DHCP n'est nécessaire dans le VLAN 30 puisque le serveur y réside déjà.

2. Le routeur a un **seul lien physique** (le « bâton ») vers le switch, sur lequel passent tous les VLAN, aller et retour. Inconvénient : ce lien unique devient un goulot d'étranglement et un point de défaillance, car le trafic inter-VLAN le traverse deux fois (entrée puis sortie).
3. Un **switch de niveau 3** avec des interfaces virtuelles (SVI, `interface vlan 10`, etc.) et `ip routing` : le routage se fait dans le switch à la vitesse du matériel, sans lien aller-retour.

## Partie B : tables de routage (intermédiaire)

### Exercice 06.4 : plus long préfixe

| Destination | Routes qui correspondent | Route choisie | Raison |
|---|---|---|---|
| `10.1.2.200` | `/0`, `/8`, `/16`, `/24`, `/25` | `10.1.2.128/25` (via 10.255.0.5) | 200 est entre 128 et 255 : le `/25` est le plus précis |
| `10.1.2.50` | `/0`, `/8`, `/16`, `/24` | `10.1.2.0/24` (via 10.255.0.4) | 50 est hors de 128-255 |
| `10.1.2.127` | `/0`, `/8`, `/16`, `/24` | `10.1.2.0/24` (via 10.255.0.4) | 127 est la dernière adresse de 0-127 |
| `10.1.9.9` | `/0`, `/8`, `/16` | `10.1.0.0/16` (via 10.255.0.3) | Hors de `10.1.2.0/24` |
| `10.9.9.9` | `/0`, `/8` | `10.0.0.0/8` (via 10.255.0.2) | Hors de `10.1.0.0/16` |
| `192.168.10.77` | `/0`, `192.168.10.0/24` | `192.168.10.0/24` (Gi0/0) | Réseau connecté |
| `172.16.0.1` | `/0` | `0.0.0.0/0` (via 203.0.113.1) | Seule la route par défaut convient |

### Exercice 06.5 : routes statiques

1. Réseaux inconnus de chaque routeur :
   - R1 connaît `192.168.1.0/24` et `10.0.12.0/30` ; il ignore `192.168.2.0/24`, `192.168.3.0/24` et `10.0.23.0/30`.
   - R2 connaît `192.168.2.0/24`, `10.0.12.0/30` et `10.0.23.0/30` ; il ignore `192.168.1.0/24` et `192.168.3.0/24`.
   - R3 connaît `192.168.3.0/24` et `10.0.23.0/30` ; il ignore `192.168.1.0/24`, `192.168.2.0/24` et `10.0.12.0/30`.
2. Configuration :

```text
R1(config)# ip route 192.168.2.0 255.255.255.0 10.0.12.2
R1(config)# ip route 192.168.3.0 255.255.255.0 10.0.12.2
R1(config)# ip route 10.0.23.0 255.255.255.252 10.0.12.2

R2(config)# ip route 192.168.1.0 255.255.255.0 10.0.12.1
R2(config)# ip route 192.168.3.0 255.255.255.0 10.0.23.2

R3(config)# ip route 192.168.1.0 255.255.255.0 10.0.23.1
R3(config)# ip route 192.168.2.0 255.255.255.0 10.0.23.1
R3(config)# ip route 10.0.12.0 255.255.255.252 10.0.23.1
```

3. Cause probable : **route retour manquante sur R3**. Le paquet du LAN A atteint un poste du LAN C si R1 et R2 le routent, mais R3 doit savoir répondre vers `192.168.1.0/24` ; sans cette route, la réponse est perdue. Confirmation : `show ip route` sur R3 (absence de `192.168.1.0/24`) et `traceroute 192.168.3.10` depuis le LAN A (la trace s'arrête au saut R2 ou R3), puis `debug ip icmp` ou une capture sur R3 qui voit la requête sans réponse. Il y a donc un **piège** : la panne vient du retour, pas de l'aller.
4. R1 et R3 sont des routeurs « en bout » (stub) : ils n'ont qu'un seul chemin. On remplace leurs routes par **une route par défaut** : `ip route 0.0.0.0 0.0.0.0 10.0.12.2` sur R1 et `ip route 0.0.0.0 0.0.0.0 10.0.23.1` sur R3. R2 garde ses routes spécifiques.

## Partie C : NAT et filtrage (intermédiaire à avancé)

### Exercice 06.6 : PAT et redirection de port

1. Table de traduction :

| Adresse locale interne | Adresse globale interne | Destination |
|---|---|---|
| `192.168.10.54:51034` | `203.0.113.2:40001` | `93.184.216.34:443` |
| `192.168.10.55:51034` | `203.0.113.2:40002` | `93.184.216.34:443` |
| `192.168.10.54:51040` | `203.0.113.2:40003` | `198.51.100.7:80` |

2. Le routeur cherche `203.0.113.2:40002` : l'entrée correspond à `192.168.10.55:51034`. La réponse est transmise à **192.168.10.55**, avec l'adresse de destination réécrite en `192.168.10.55:51034` (la source reste `93.184.216.34:443`).
3. Le routeur distingue les connexions par leur **port public** : deux postes peuvent utiliser le même port source local car les ports publics attribués sont différents (40001 et 40002). C'est tout le principe du PAT.
4. Redirection :

```text
rb-gw(config)# ip nat inside source static tcp 192.168.30.21 443 203.0.113.2 443
```

```bash
iptables -t nat -A PREROUTING -p tcp -d 203.0.113.2 --dport 443 -j DNAT --to-destination 192.168.30.21:443
iptables -A FORWARD -p tcp -d 192.168.30.21 --dport 443 -j ACCEPT
```

La seconde règle `iptables` autorise le transfert dans la chaîne `FORWARD` (si la politique par défaut est de refuser).

5. Environ **64 000** (les ports de 1024 à 65 535) : à partir d'une seule adresse publique, chaque destination (adresse et port) tolère donc de l'ordre de 64 000 connexions simultanées. Au-delà, la table sature et les nouvelles connexions échouent.
6. Avec le CGNAT, l'opérateur traduit lui-même les adresses privées `100.64.0.0/10` du client vers un petit nombre d'adresses publiques partagées. Le client n'a pas d'adresse publique propre : aucune redirection de port n'est possible depuis Internet jusqu'à lui. Il faut passer par un VPN sortant, un tunnel inverse ou une adresse IPv6.

### Exercice 06.7 : liste de contrôle d'accès

1. ACL :

```text
ip access-list extended VLAN10-IN
 permit tcp 192.168.10.0 0.0.0.255 host 192.168.30.21 eq 80
 permit tcp 192.168.10.0 0.0.0.255 host 192.168.30.21 eq 443
 permit udp 192.168.10.0 0.0.0.255 host 192.168.30.10 eq 53
 deny   ip 192.168.10.0 0.0.0.255 192.168.30.0 0.0.0.255
 deny   ip 192.168.10.0 0.0.0.255 192.168.20.0 0.0.0.255
 permit ip 192.168.10.0 0.0.0.255 any
!
interface GigabitEthernet0/0.10
 ip access-group VLAN10-IN in
```

2. Évaluation :

| Paquet | Résultat | Ligne appliquée |
|---|---|---|
| a | Permis | Ligne 2 (TCP 443 vers le serveur web) |
| b | Refusé | Ligne 4 (SSH vers le VLAN 30, pas d'exception plus haut) |
| c | Permis | Ligne 3 (DNS) |
| d | Refusé | Ligne 4 (SMB vers `192.168.30.20`) |
| e | Permis | Ligne 6 (Internet) |
| f | Refusé | Ligne 5 (VLAN 20) |

La ligne 5 est celle qui répond à la politique : sans elle, le paquet f serait autorisé par `permit ip ... any`, car le VLAN 20 n'est pas dans la ligne 4. Une ACL se lit **de haut en bas** et la première ligne qui correspond s'applique.

3. Toute ACL se termine par un `deny ip any any` **implicite** : un paquet qui ne correspond à aucune ligne est refusé. Ici il n'a pas d'effet puisque la dernière ligne autorise tout le reste. L'ordre est décisif car les lignes spécifiques doivent précéder les lignes générales : placer `permit ip ... any` en premier rendrait toutes les autres lignes inutiles.

## Partie D : étude de cas (avancé)

### Exercice 06.8 : les postes du VLAN 20 sont isolés

1. Deux anomalies :
   - **Le VLAN 20 n'est pas autorisé sur le trunk** : `Vlans allowed on trunk : 10,30`. Les trames du VLAN 20 n'atteignent jamais le routeur, ni son relais DHCP.
   - **La sous-interface `Gi0/0.20` n'a pas de relais DHCP** (`ip helper-address`) : même une fois le trunk corrigé, le DISCOVER broadcast du VLAN 20 ne parviendra pas au serveur DHCP, situé dans un autre VLAN.
2. Corrections :

```text
sw1(config)# interface GigabitEthernet0/24
sw1(config-if)# switchport trunk allowed vlan add 20

rb-gw(config)# interface GigabitEthernet0/0.20
rb-gw(config-subif)# ip helper-address 192.168.30.10
```

Il faut s'assurer aussi que le serveur DHCP a bien une plage pour `192.168.20.0/24`, que le routeur a une adresse sur ce réseau (c'est le cas : `192.168.20.1`) et que l'ACL éventuelle laisse passer le DHCP.

3. Tests dans l'ordre :
   1. `show interfaces trunk` : le VLAN 20 est autorisé et actif (forwarding).
   2. Sur un poste : renouveler l'adresse (`ipconfig /renew` ou `dhclient -v eth0`) ; l'adresse obtenue est `192.168.20.x`, avec la passerelle `192.168.20.1`.
   3. `ping 192.168.20.1` depuis le poste (couche 3 locale, passerelle).
   4. `ping 192.168.30.10` (inter-VLAN, selon l'ACL) ou `nslookup` vers le serveur DNS.
   5. Accès à un service réel (`curl` vers le serveur web).
   Cette démarche suit l'ordre des couches, de la plus basse vers la plus haute : on s'arrête au premier échec.

---

# 07. Wi-Fi, sécurité et administration

*Corrections de la série 07 : Wi-Fi, sécurité et administration.*

## Partie A : Wi-Fi (débutant à intermédiaire)

### Exercice 07.1 : standards Wi-Fi

| Norme IEEE | Nom commercial | Bandes |
|---|---|---|
| 802.11n | Wi-Fi 4 | 2,4 GHz et 5 GHz |
| 802.11ac | Wi-Fi 5 | 5 GHz uniquement |
| 802.11ax | Wi-Fi 6 (Wi-Fi 6E avec la bande 6 GHz) | 2,4 GHz et 5 GHz ; 6 GHz pour la variante 6E |
| 802.11be | Wi-Fi 7 | 2,4 GHz, 5 GHz et 6 GHz |

**5 GHz contre 2,4 GHz.** La bande 5 GHz dispose de beaucoup plus de canaux non chevauchants et autorise des largeurs de canal plus grandes (40, 80, 160 MHz) : le débit est meilleur et les interférences moindres. En revanche, une fréquence plus élevée est davantage atténuée par les murs et la distance : la portée est plus faible.

### Exercice 07.2 : plan de canaux

1. Une affectation correcte : **A = canal 1, B = canal 6, C = canal 11**. B est voisin des deux autres, il prend le canal central ; A et C, éloignés, pourraient même partager un canal, mais l'usage des trois canaux indépendants est plus sûr. Mettre les trois sur le canal 6 les ferait partager le même temps d'antenne : les stations des trois cellules se disputeraient le canal (interférence co-canal), et le débit total chuterait.
2. Il n'existe que **trois** canaux sans recouvrement en 2,4 GHz : D doit réutiliser un canal déjà employé, ce qui cause des interférences co-canal avec une cellule voisine. Atténuations : diminuer la puissance d'émission, activer la bande 5 GHz (beaucoup de canaux), ou répartir les clients entre les bandes.
3. Un recouvrement d'environ **15 à 20 %** entre cellules voisines (signal d'au moins -67 dBm au point de bascule) : trop faible, la connexion est perdue avant d'être transférée ; trop fort, les cellules se perturbent.
4. Les débits de base les plus bas (1, 2, 5,5 Mbit/s) servent de repli aux anciens appareils, mais occupent énormément de temps d'antenne (les balises et les trames de gestion sont envoyées au plus bas débit de base) et agrandissent artificiellement la cellule. Les désactiver améliore le débit global et force les clients éloignés à changer de point d'accès.

### Exercice 07.3 : choisir la sécurité Wi-Fi

| Situation | Sécurité | Réseau |
|---|---|---|
| 1. Maison | **WPA3-Personal** (ou mode de transition WPA2/WPA3 pour les anciens appareils), phrase de passe longue | Réseau domestique ; réseau invités séparé si le routeur le permet |
| 2. PME de 20 salariés | **WPA2/WPA3-Enterprise (802.1X)** avec un serveur RADIUS relié à l'annuaire : chaque salarié a ses identifiants, la révocation est individuelle | VLAN du personnel, éventuellement VLAN dynamique selon le groupe |
| 3. Visiteurs à l'accueil | SSID dédié, réseau ouvert avec portail captif, ou mot de passe simple affiché et renouvelé ; isolation des clients | VLAN invités, accès Internet seul, débit limité |
| 4. Capteurs WPA2-Personal | SSID **dédié** en WPA2-Personal AES (jamais WEP ni TKIP), clé longue et unique, WPS désactivé | VLAN « objets », pare-feu limitant les flux aux seuls serveurs nécessaires |

### Exercice 07.4 : interpréter des mesures

1. SNR = signal - bruit. Salle 1 : -62 - (-92) = **30 dB**. Salle 2 : -78 - (-90) = **12 dB**.
2. Salle 1 : 30 dB et un signal supérieur à -67 dBm : conforme pour les données et la voix. Salle 2 : 12 dB est très insuffisant et le signal (-78 dBm) est sous le seuil de -67 dBm : la visioconférence saccade, ce que confirme l'observation.
3. Actions : rapprocher ou ajouter un point d'accès (couverture), vérifier le plan de canaux et réduire les interférences, passer en 5 GHz pour le trafic sensible, supprimer les obstacles (ou déplacer l'antenne), ajuster la puissance des points d'accès voisins.

## Partie B : sécurité (intermédiaire)

### Exercice 07.5 : menaces et contre-mesures

| Attaque | Contre-mesure | Principe |
|---|---|---|
| 1. ARP spoofing | **B** Dynamic ARP Inspection | Le switch refuse les réponses ARP qui ne correspondent pas à la table de confiance de DHCP snooping |
| 2. Serveur DHCP pirate | **D** DHCP snooping | Seuls les ports « de confiance » peuvent envoyer des offres DHCP |
| 3. Inondation de la table MAC | **E** Sécurité de port | Nombre limité d'adresses MAC par port |
| 4. Saut de VLAN | **F** Pas de VLAN natif par défaut, ports d'accès explicites | Aucune négociation de trunk, trunks restreints |
| 5. Force brute SSH | **A** Authentification par clé, `fail2ban` | Aucun mot de passe à deviner, blocage après échecs |
| 6. Écoute du trafic en clair | **C** Protocoles chiffrés | SSH, HTTPS ; Telnet et HTTP interdits |

### Exercice 07.6 : durcir un switch d'accès

1. Configuration des ports :

```text
sw1(config)# interface range GigabitEthernet0/1 - 12
sw1(config-if-range)# switchport mode access
sw1(config-if-range)# switchport port-security
sw1(config-if-range)# switchport port-security maximum 2
sw1(config-if-range)# switchport port-security mac-address sticky
sw1(config-if-range)# switchport port-security violation restrict
sw1(config-if-range)# spanning-tree portfast
sw1(config-if-range)# spanning-tree bpduguard enable
sw1(config-if-range)# exit
sw1(config)# interface range GigabitEthernet0/13 - 22
sw1(config-if-range)# shutdown
```

Il est recommandé de placer aussi les ports éteints dans un VLAN inutilisé (par exemple `switchport access vlan 999`).

2. Accès SSH :

```text
sw1(config)# ip domain-name entreprise.local
sw1(config)# crypto key generate rsa modulus 2048
sw1(config)# ip ssh version 2
sw1(config)# username admin privilege 15 secret MotDePasseLongEtUnique
sw1(config)# line vty 0 15
sw1(config-line)# transport input ssh
sw1(config-line)# login local
```

Le nom d'hôte doit aussi être défini (`hostname sw1`) avant de générer la clé. Remplacez le mot de passe de l'exemple par un secret robuste.

3. Modes de violation :

| Mode | Trames de l'hôte non autorisé | Journal et compteur | État du port |
|---|---|---|---|
| `protect` | Rejetées | Non | Reste actif |
| `restrict` | Rejetées | Oui (message et compteur) | Reste actif |
| `shutdown` (par défaut) | Rejetées | Oui | Port désactivé (`err-disabled`) jusqu'à intervention |

### Exercice 07.7 : politique de pare-feu avec une DMZ

| Source vers destination | Politique | Justification |
|---|---|---|
| WAN vers DMZ | **Autorisé** : TCP 80 et 443 vers `172.16.50.10` uniquement | Le service est public ; on n'expose que les ports utiles |
| WAN vers LAN | **Refusé** (sauf réponses aux connexions sortantes) | Aucun service interne ne doit être joignable depuis Internet |
| LAN vers DMZ | **Autorisé** : TCP 443 pour la consultation ; TCP 22 limité aux postes d'administration | L'administration est restreinte à quelques postes |
| DMZ vers LAN | **Refusé** (sauf flux précis et documentés, par exemple vers une base de données sur un port défini) | Si la DMZ est compromise, l'attaquant ne doit pas atteindre le LAN |
| LAN vers WAN | **Autorisé** : TCP 80 et 443, DNS (UDP/TCP 53) via le résolveur de l'entreprise | Usage courant, filtrable par proxy |
| DMZ vers WAN | **Restreint** : DNS vers un résolveur défini, HTTP(S) vers les dépôts de mises à jour | Un serveur compromis ne doit pas pouvoir contacter librement l'extérieur |

### Exercice 07.8 : VPN

1. Un VPN **site à site** relie en permanence deux réseaux (par exemple le siège et une agence) entre deux routeurs ou pare-feu ; les postes n'ont rien à installer. Un VPN d'**accès distant** relie un poste nomade (télétravail) au réseau de l'entreprise, avec un logiciel client et une authentification de l'utilisateur.
2. Comparaison :

| Critère | IPsec | OpenVPN | WireGuard |
|---|---|---|---|
| Niveau | Réseau (couche 3) | Applicatif (TLS), tunnel de couche 3 ou 2 | Réseau (couche 3) |
| Transport | ESP (protocole 50) et UDP 500/4500 pour IKE | UDP 1194 ou TCP 443 | UDP (un port au choix) |
| Configuration | Complexe, nombreuses options, interopérabilité délicate | Moyenne | Très simple (clés publiques, adresses autorisées) |
| Particularité | Standard des VPN site à site | Traverse facilement les pare-feu (TCP 443) | Code compact, performances élevées, algorithmes modernes fixes |

3. **Non.** Le VPN protège la portion entre le client et l'extrémité du tunnel. Après le VPN, le trafic repart sur le réseau de destination, en clair si le service lui-même ne chiffre pas (HTTP sans TLS). Un VPN commercial ne fait que déplacer la confiance vers son fournisseur.

## Partie C : administration réseau (avancé)

### Exercice 07.9 : NTP, syslog et SNMP

1. Toutes les machines doivent partager la même heure pour **corréler les journaux** de plusieurs équipements lors d'un incident. Conséquences d'une dérive : (a) impossible de reconstituer la chronologie d'une attaque ; (b) les certificats TLS paraissent expirés ou pas encore valables ; (c) l'authentification Kerberos échoue au-delà de 5 minutes d'écart ; (d) les codes à usage unique (TOTP) sont refusés.
2. Niveaux syslog :

| Niveau | Nom |
|---|---|
| 0 | Emergency |
| 1 | Alert |
| 2 | Critical |
| 3 | Error |
| 4 | Warning |
| 5 | Notice |
| 6 | Informational |
| 7 | Debug |

3. **SNMP v2c** n'authentifie qu'avec une « communauté » (un mot de passe en clair) et ne chiffre pas les échanges. **SNMP v3** apporte des utilisateurs, une authentification (SHA) et un chiffrement (AES) : on recommande la v3 en mode `authPriv`, avec des accès en lecture seule.
4. Indicateurs : état des interfaces (up/down), débit et taux d'erreurs (CRC, rejets), charge CPU et mémoire, température et ventilateurs, alimentation et budget PoE, durée de fonctionnement (redémarrages), taille de la table MAC, état de STP et des liens agrégés.

### Exercice 07.10 : disponibilité

1. Année de 365 jours = 8760 heures. Indisponibilité = (1 - disponibilité) x 8760 h.
   - 99,5 % : 0,005 x 8760 = **43,8 heures** par an ;
   - 99,9 % : 0,001 x 8760 = 8,76 heures, soit **8 h 45 min 36 s** ;
   - 99,99 % : 0,0001 x 8760 = 0,876 heure, soit **52,56 minutes**.
2. Le service est coupé seulement si **les deux** liens sont en panne simultanément. Probabilité d'indisponibilité : 0,005 x 0,005 = 0,000 025. Disponibilité : **99,9975 %**, soit environ 0,000 025 x 8760 = 0,219 h, ou **13,1 minutes** d'indisponibilité par an. Ce calcul suppose des pannes indépendantes : deux liens passant par le même fourreau ne le sont pas.
3. Dispositifs : second lien Internet (opérateurs différents), équipements redondants (deux switchs de cœur, protocole de redondance de passerelle), agrégation de liens (LACP), onduleurs et alimentations redondantes, sauvegarde des configurations et matériel de rechange, supervision avec alertes.

---

# 08. Diagnostic et études de cas

*Corrections de la série 08 : Diagnostic et études de cas.*

## Partie A : méthode et commandes (débutant)

### Exercice 08.1 : choisir la bonne commande

| Besoin | Windows | Linux |
|---|---|---|
| Configuration IP complète | `ipconfig /all` | `ip addr` ou `ip -br addr` |
| Joignabilité | `ping hôte` | `ping -c 4 hôte` |
| Chemin des paquets | `tracert hôte` | `traceroute hôte` (ou `tracepath`) |
| Cache ARP | `arp -a` | `ip neigh show` |
| Table de routage | `route print` | `ip route show` |
| Résolution de nom | `nslookup nom` ou `Resolve-DnsName nom` | `dig nom` ou `getent hosts nom` |
| Ports en écoute | `netstat -ano` ou `Get-NetTCPConnection -State Listen` | `ss -ltnup` |
| Test d'un port TCP | `Test-NetConnection hôte -Port 443` | `nc -vz hôte 443` |
| Vider le cache DNS | `ipconfig /flushdns` | `resolvectl flush-caches` |
| Renouveler le bail DHCP | `ipconfig /release` puis `ipconfig /renew` | `sudo dhclient -r && sudo dhclient` (ou via NetworkManager) |

### Exercice 08.2 : la démarche de diagnostic

1. Ordre : **(b)** lien physique, **(c)** adresse IP, masque, passerelle, **(a)** ping de la passerelle, **(f)** ping d'une adresse distante, **(e)** résolution de noms, **(d)** service applicatif. Chaque étape valide une couche de plus : on s'arrête à la première qui échoue.
2. Bonnes pratiques : définir précisément le symptôme et sa portée (qui est touché ?) ; faire **une seule modification à la fois** ; noter ce qui est testé et le résultat ; connaître la dernière modification effectuée (« qu'est-ce qui a changé ? ») ; avoir une procédure de retour en arrière ; documenter l'incident.
3. Du **bas vers le haut** : on part du câble et on monte ; méthode sûre, adaptée quand rien ne fonctionne ou qu'on n'a aucune piste. Du **haut vers le bas** : on part de l'application et on descend ; plus rapide quand le symptôme est précis (une seule application en défaut). Un symptôme partiel oriente souvent vers la méthode « diviser pour régner » : tester une couche intermédiaire (par exemple un `ping`) pour savoir de quel côté se trouve la panne.

### Exercice 08.3 : interpréter des sorties

| Sortie | Diagnostic | Cause probable |
|---|---|---|
| a | Adresse APIPA `169.254.x.y` : le poste n'a pas obtenu de bail DHCP | Serveur DHCP injoignable, câble ou VLAN incorrect, plage épuisée, relais DHCP absent |
| b | « Destination Host Unreachable » émis par le poste lui-même (source `192.168.10.54`) : l'ARP n'obtient pas de réponse | Hôte éteint ou débranché, mauvais VLAN, adresse inexistante. Le message provient de l'émetteur : le poste n'a pas pu résoudre l'adresse MAC |
| c | « Request timed out » : les paquets partent mais rien ne revient | Pare-feu qui filtre l'ICMP, route retour absente, hôte éteint |
| d | Échec de résolution du nom | Serveur DNS inaccessible ou mal configuré, nom inexistant, suffixe de domaine absent ; l'IP seule peut être joignable |
| e | « Destination Net Unreachable » émis par `192.168.10.1` : la passerelle n'a pas de route vers le réseau | Route par défaut manquante sur le routeur, liaison Internet tombée |

La différence entre b et e : dans b, c'est l'émetteur qui conclut (ARP sans réponse) ; dans e, c'est un **routeur** (`192.168.10.1`) qui répond par un message ICMP de type 3, ce qui prouve que la passerelle est joignable.

## Partie B : exercices de diagnostic (intermédiaire)

### Exercice 08.4 : trouver l'erreur de configuration

| Poste | Anomalie | Symptôme |
|---|---|---|
| P1 | Aucune | Fonctionne |
| P2 | La passerelle `192.168.10.10` est un autre poste, pas le routeur | Accès au réseau local normal, aucune sortie du réseau (ou échecs aléatoires si cette machine ne route pas) |
| P3 | Masque `/25` : le réseau devient `192.168.10.0/25` (adresses 0 à 127) et la passerelle `.1` y est ; mais les hôtes de `.128` à `.254` sont jugés « hors réseau » | P3 voit les machines d'adresses supérieures à 127 comme distantes et leur envoie le trafic via la passerelle ; accès asymétrique, comportement incohérent |
| P4 | **Doublon** d'adresse avec P1 (`192.168.10.20`) | Connexions intermittentes, alerte « conflit d'adresse IP » |
| P5 | Adresse `192.168.1.23/24` : réseau `192.168.1.0/24`, différent de la passerelle `192.168.10.1` | Aucune communication : la passerelle n'est pas dans le même réseau |

### Exercice 08.5 : lire une table ARP et une table de routage

1. `FAILED` : le poste a envoyé des requêtes ARP pour `192.168.10.77` et n'a reçu **aucune réponse**. L'hôte est éteint, débranché, absent du VLAN ou n'existe pas.
2. Il manque la **route par défaut** (`default via 192.168.10.1`). Le poste ne sait joindre que `192.168.10.0/24` et le lien local. Une cause fréquente : le bail DHCP n'a pas fourni de passerelle (option 3).
3. Ajout provisoire : `sudo ip route add default via 192.168.10.1 dev eth0`. Pour la rendre permanente, on la définit dans la configuration réseau du système (fichier `netplan`, profil NetworkManager ou serveur DHCP qui fournit l'option 3), car une route ajoutée à la main disparaît au redémarrage.
4. `169.254.0.0/16` est la route de l'adressage **lien local (APIPA)**, présente par défaut ; elle ne permet de joindre que des hôtes du même lien ayant eux aussi une adresse `169.254.x.y`.

### Exercice 08.6 : résolution de noms

1. Le **serveur DNS principal** (`192.168.30.10`) répond `NXDOMAIN` : il n'a pas l'enregistrement. Le serveur **secondaire** (`192.168.30.11`) connaît le nom et donne `192.168.30.21`. Le serveur `192.168.30.21` est joignable (`ping` OK, TTL 63 : un routeur traversé). Le **poste** n'a pas de problème réseau : la défaillance vient de la zone DNS du serveur principal.
2. Pistes : l'enregistrement a été supprimé ou n'a pas été créé ; la zone n'est plus synchronisée entre le principal et le secondaire (transfert de zone en échec, numéro de série de la SOA) ; le serveur principal interroge une mauvaise zone ou est mal configuré (zone invalide, redirecteur).
3. Contournement : ajouter une ligne dans le fichier `hosts` du poste (`192.168.30.21 srv-web.entreprise.local`). Ce n'est pas durable : à l'échelle de nombreux postes, la maintenance est impossible, et l'entrée devient fausse dès que l'adresse change, ce qui masque la vraie panne.

## Partie C : études de cas (avancé)

### Exercice 08.7 : étude de cas : le réseau du cabinet Lambert

1. Hypothèses par couche :
   - **Couche 1** : câble de la passerelle ou du switch principal débranché lors du passage de l'électricien, bloc d'alimentation, coupure électrique ayant redémarré certains équipements ;
   - **Couche 2** : le segment où se trouvent le routeur et le NAS est isolé du reste (un lien entre deux switchs coupé ou en boucle bloquée) ;
   - **Couche 3** : peu probable (pas de changement d'adressage rapporté).

   Faits : le poste voisin répond (donc le switch du poste fonctionne) ; ni la passerelle ni le NAS ne répondent et l'ARP reste incomplet : ces deux équipements sont **hors de portée au niveau 2**, ils partagent probablement un chemin commun.
2. Vérifier d'abord : le voyant et l'état du lien entre les deux switchs ; l'alimentation du second switch et du routeur ; les câbles débranchés ou mal enfichés dans le local technique ; les ports éteints (voyants).
3. Le **lien d'interconnexion** entre le switch principal et le second switch (câble, prise, port, éventuel duplex), ainsi que l'alimentation du second switch : c'est le point de défaillance commun à la passerelle et au NAS.
4. Fiche d'incident :

| Rubrique | Contenu |
|---|---|
| Symptôme | Perte d'accès à Internet et au NAS pour tous les postes |
| Portée | 15 postes ; réseau local entre postes inchangé |
| Cause | Lien d'interconnexion entre switchs débranché lors de l'intervention électrique (à confirmer) |
| Correction | Rebranchement du câble, vérification des voyants, `ping` de la passerelle et du NAS |
| Prévention | Étiqueter les câbles, protéger le local technique, ajouter un second lien (avec STP), surveiller la passerelle par supervision |

### Exercice 08.8 : étude de cas : lenteurs intermittentes

1. Les débits sont de 931 Mbit/s en entrée et 934 Mbit/s en sortie sur un lien de 1000 Mbit/s en full-duplex : **environ 93 % d'utilisation dans chaque sens**. Le lien est presque saturé. Les `output drops` indiquent que la file d'attente de sortie de l'interface déborde : des paquets sont rejetés faute de place, ce qui provoque des retransmissions TCP et les lenteurs constatées.
2. Avec le routage inter-VLAN sur un seul lien (« router on a stick »), chaque paquet qui passe d'un VLAN à l'autre traverse le trunk **deux fois** : une fois du switch vers le routeur, puis une fois du routeur vers le switch. Les deux sens du trunk portent donc le même volume (d'où des débits d'entrée et de sortie presque égaux ici) et **tous les flux entre VLAN se partagent 1 Gbit/s**. Les accès de la comptabilité vers `srv-fic` consomment ce lien dès que quelques postes copient de gros fichiers en même temps.
3. Solutions :
   1. **Agréger** deux liens (EtherChannel avec LACP) entre le switch et le routeur : coût faible, double la capacité ;
   2. **Passer le lien à 10 Gbit/s** (modules SFP+ et interface de routeur correspondante) ;
   3. **Router dans un switch de niveau 3** (SVI) : le trafic inter-VLAN ne sort plus du switch, et le routeur ne gère plus que l'accès Internet. C'est la solution structurante.
4. Mesures complémentaires : relever l'utilisation par période (supervision SNMP, graphique sur plusieurs jours) ; identifier les flux dominants (NetFlow, `show interfaces` par port, capture) ; vérifier que les sauvegardes ou synchronisations de la comptabilité ne s'exécutent pas l'après-midi ; tester une copie de fichier avec et sans le routage inter-VLAN pour comparer.

### Exercice 08.9 : étude de cas : le serveur injoignable depuis un seul VLAN

1. Causes possibles : une **ACL** ou règle de pare-feu bloque le VLAN 50 vers le VLAN 30 (intentionnelle ou non) ; une **route** manquante ou erronée entre les VLAN ; la sous-interface ou le SVI du VLAN 30 n'a pas de route de retour pour `192.168.50.0/24` ; un mauvais masque ou une mauvaise passerelle sur le serveur.
2. Commandes : `show ip route 192.168.30.21` (route présente ?) ; `show access-lists` et `show ip interface GigabitEthernet0/0.50` (ACL appliquée ?) ; `show ip interface brief` (état des interfaces) ; `show running-config | section interface` (configuration des sous-interfaces) ; sur le routeur, `ping 192.168.30.21 source 192.168.50.1` (test avec la bonne source).
3. Dans une organisation qui **isole volontairement** les invités, la cause la plus probable est la **politique de filtrage** : le VLAN 50 n'est pas censé joindre le VLAN 30. Ce n'est pas une panne mais le comportement attendu. La fiche d'incident doit le documenter (« comportement conforme à la politique ») et décider d'un traitement : expliquer à l'utilisateur, ou ouvrir un flux précis après validation sécurité.

---

# 09. Travaux pratiques

*Corrections de la série 09 : Travaux pratiques.*

## Présentation des travaux pratiques

Cette correction donne, pour chaque travail, la configuration complète, les sorties attendues et les réponses aux questions. Les sorties réelles peuvent différer légèrement (versions, adresses MAC, durées). L'important est d'en comprendre la logique. Avant de comparer votre travail avec cette correction, vérifiez-le avec les critères de réussite de l'énoncé.

## Travail 09.1 : VLAN, routage inter-VLAN et DHCP (Packet Tracer)

### Configuration du switch SW1

```text
SW1(config)# vlan 10
SW1(config-vlan)# name Postes
SW1(config-vlan)# vlan 20
SW1(config-vlan)# name Compta
SW1(config-vlan)# vlan 999
SW1(config-vlan)# name Natif
SW1(config-vlan)# exit
SW1(config)# interface range FastEthernet0/1 - 2
SW1(config-if-range)# switchport mode access
SW1(config-if-range)# switchport access vlan 10
SW1(config-if-range)# exit
SW1(config)# interface range FastEthernet0/3 - 4
SW1(config-if-range)# switchport mode access
SW1(config-if-range)# switchport access vlan 20
SW1(config-if-range)# exit
SW1(config)# interface GigabitEthernet0/1
SW1(config-if)# switchport mode trunk
SW1(config-if)# switchport trunk native vlan 999
SW1(config-if)# switchport trunk allowed vlan 10,20
```

### Configuration du routeur R1

```text
R1(config)# interface GigabitEthernet0/0
R1(config-if)# no shutdown
R1(config-if)# exit
R1(config)# interface GigabitEthernet0/0.10
R1(config-subif)# encapsulation dot1Q 10
R1(config-subif)# ip address 192.168.10.1 255.255.255.0
R1(config-subif)# exit
R1(config)# interface GigabitEthernet0/0.20
R1(config-subif)# encapsulation dot1Q 20
R1(config-subif)# ip address 192.168.20.1 255.255.255.0
R1(config-subif)# exit
R1(config)# ip dhcp excluded-address 192.168.10.1 192.168.10.9
R1(config)# ip dhcp excluded-address 192.168.20.1 192.168.20.9
R1(config)# ip dhcp pool VLAN10
R1(dhcp-config)# network 192.168.10.0 255.255.255.0
R1(dhcp-config)# default-router 192.168.10.1
R1(dhcp-config)# dns-server 8.8.8.8
R1(dhcp-config)# exit
R1(config)# ip dhcp pool VLAN20
R1(dhcp-config)# network 192.168.20.0 255.255.255.0
R1(dhcp-config)# default-router 192.168.20.1
R1(dhcp-config)# dns-server 8.8.8.8
```

Comme le routeur est lui-même le serveur DHCP, il n'a pas besoin de `ip helper-address`. Si le serveur DHCP était un autre équipement, il faudrait l'ajouter aux sous-interfaces.

### Pourquoi les PC n'ont-ils pas d'adresse avant la configuration du routeur ?

Le DHCPDISCOVER est un broadcast émis dans le VLAN du PC. Sans routeur (donc sans serveur DHCP ni passerelle dans ce VLAN), personne ne répond : le PC reste sans adresse (ou prend une adresse `169.254.x.y`).

### Vérifications attendues

```text
SW1# show interfaces trunk
Port        Mode         Encapsulation  Status        Native vlan
Gi0/1       on           802.1q         trunking      999

Port        Vlans allowed on trunk
Gi0/1       10,20
```

```text
R1# show ip dhcp binding
IP address       Client-ID/Hardware address   Lease expiration   Type
192.168.10.10    0001.xxxx.xxxx               ...                Automatic
192.168.10.11    0002.xxxx.xxxx               ...                Automatic
192.168.20.10    0003.xxxx.xxxx               ...                Automatic
192.168.20.11    0004.xxxx.xxxx               ...                Automatic
```

```text
R1# show ip route
C    192.168.10.0/24 is directly connected, GigabitEthernet0/0.10
L    192.168.10.1/32 is directly connected, GigabitEthernet0/0.10
C    192.168.20.0/24 is directly connected, GigabitEthernet0/0.20
L    192.168.20.1/32 is directly connected, GigabitEthernet0/0.20
```

### Extension : ACL

```text
R1(config)# access-list 120 deny ip 192.168.20.0 0.0.0.255 192.168.10.0 0.0.0.255
R1(config)# access-list 120 permit ip any any
R1(config)# interface GigabitEthernet0/0.20
R1(config-subif)# ip access-group 120 in
```

Le `ping` de PC3 vers PC1 échoue (message « Destination host unreachable » renvoyé par le routeur) ; le `ping` de PC3 vers `192.168.20.1` fonctionne, car son adresse de destination n'est pas dans `192.168.10.0/24`.

### Réponses aux questions

1. L'interface physique sert de support aux sous-interfaces : c'est chacune d'elles qui porte l'adresse d'un VLAN et sert de passerelle. L'interface physique ne doit pas avoir d'adresse propre (sinon elle appartiendrait à un VLAN non étiqueté).
2. Les PC ont un TTL initial de 128 (Packet Tracer) ; la réponse d'un ping entre VLAN revient avec un TTL de **127** : le TTL a été décrémenté d'une unité, preuve qu'**un routeur** a été traversé. Un ping dans le même VLAN affiche 128.
3. Sur la sous-interface `Gi0/0.20`, **en entrée** (`in`) : le filtrage s'applique dès l'arrivée du paquet issu du VLAN 20, avant la décision de routage, ce qui évite de traiter inutilement un paquet qui sera refusé. Placer l'ACL au plus près de la source du trafic à bloquer est la règle générale pour les ACL étendues.

## Travail 09.2 : routage par défaut, PAT et redirection de port (Packet Tracer)

### Configuration d'ISP

```text
ISP(config)# interface GigabitEthernet0/0
ISP(config-if)# ip address 203.0.113.1 255.255.255.252
ISP(config-if)# no shutdown
ISP(config-if)# exit
ISP(config)# interface GigabitEthernet0/1
ISP(config-if)# ip address 198.51.100.1 255.255.255.0
ISP(config-if)# no shutdown
```

### Configuration d'EDGE

```text
EDGE(config)# interface GigabitEthernet0/0
EDGE(config-if)# ip address 192.168.10.1 255.255.255.0
EDGE(config-if)# ip nat inside
EDGE(config-if)# no shutdown
EDGE(config-if)# exit
EDGE(config)# interface GigabitEthernet0/1
EDGE(config-if)# ip address 203.0.113.2 255.255.255.252
EDGE(config-if)# ip nat outside
EDGE(config-if)# no shutdown
EDGE(config-if)# exit
EDGE(config)# ip route 0.0.0.0 0.0.0.0 203.0.113.1
EDGE(config)# access-list 1 permit 192.168.10.0 0.0.0.255
EDGE(config)# ip nat inside source list 1 interface GigabitEthernet0/1 overload
EDGE(config)# ip nat inside source static tcp 192.168.10.20 80 203.0.113.2 80
```

### Observations

- **Sans route par défaut** : `ping 198.51.100.20` échoue dès le premier saut (« Destination host unreachable ») : EDGE n'a pas de route vers `198.51.100.0/24`.
- **Avec la route par défaut mais sans NAT** : la requête atteint le serveur externe, qui répond à l'adresse `192.168.10.10`. Or ISP n'a **aucune route** vers un réseau privé : il ne sait pas où envoyer la réponse et la détruit (le mode simulation montre la réponse qui s'arrête à ISP). La commande répond par un délai dépassé.
- **Avec le PAT** : la source est réécrite en `203.0.113.2`, adresse que ISP connaît. Le ping réussit.

```text
EDGE# show ip nat translations
Pro  Inside global         Inside local       Outside local      Outside global
icmp 203.0.113.2:1         192.168.10.10:1    198.51.100.20:1    198.51.100.20:1
tcp  203.0.113.2:80        192.168.10.20:80   ---                ---
```

Les identifiants ICMP et les ports varient d'une exécution à l'autre.

### Réponses aux questions

1. La requête porte l'adresse source privée `192.168.10.10` : le serveur externe y répond, mais l'ISP n'a pas de route vers ce réseau (les adresses privées ne sont pas routées sur Internet) et jette le paquet.
2. Il voit l'adresse **`203.0.113.2`**, l'adresse publique d'EDGE, jamais l'adresse privée.
3. Pas de conflit : EDGE attribue à chaque connexion un **port public différent**. Si deux postes utilisent le même port source local (par exemple 51034), ils reçoivent deux ports publics distincts. La table de traduction permet de retrouver pour chaque réponse le bon poste et le bon port d'origine.

## Travail 09.3 : diagnostic sous Linux

### Exemple de relevé

| Élément | Exemple de valeur |
|---|---|
| Interface, adresse IP, préfixe | `eth0`, `192.168.10.54/24` |
| Adresse MAC de l'interface | `02:42:c0:a8:0a:36` (propre à chaque machine) |
| Passerelle par défaut | `192.168.10.1` (ligne `default via ...` de `ip route`) |
| MAC de la passerelle | `00:00:5e:00:53:01` (`ip neigh`, état `REACHABLE`) |
| Serveur DNS utilisé | `192.168.30.10` (`resolvectl status`, ligne `Current DNS Server`) |
| Nombre de sauts vers `8.8.8.8` | Dépend du réseau (par exemple 7) |
| MTU utile mesuré | 1500 si `-s 1472` passe : 1472 + 8 + 20 |
| TTL de la réponse de la passerelle | 64 (Linux), 255 (équipement Cisco), 128 (Windows) |

### Sorties typiques

```text
$ ip -br addr
lo      UNKNOWN  127.0.0.1/8 ::1/128
eth0    UP       192.168.10.54/24 fe80::...

$ ip route show
default via 192.168.10.1 dev eth0 proto dhcp metric 100
192.168.10.0/24 dev eth0 proto kernel scope link src 192.168.10.54 metric 100

$ sudo tcpdump -ni lo -c 12 'tcp port 8080'
IP 127.0.0.1.52010 > 127.0.0.1.8080: Flags [S], seq 1234, length 0
IP 127.0.0.1.8080 > 127.0.0.1.52010: Flags [S.], seq 5678, ack 1235, length 0
IP 127.0.0.1.52010 > 127.0.0.1.8080: Flags [.], ack 5679, length 0
IP 127.0.0.1.52010 > 127.0.0.1.8080: Flags [P.], seq 1235:1308, ack 5679, length 73
...
```

### Réponses aux questions

1. L'option **`+trace`** : `dig` interroge d'abord un serveur racine, puis un serveur du domaine de premier niveau (`.com`), puis les serveurs autoritaires de `example.com`. On voit donc les trois étapes de la délégation, avec les enregistrements NS retournés à chaque niveau.
2. Les trois paquets : `[S]` (SYN), `[S.]` (SYN, ACK) et `[.]` (ACK). Dans la notation `tcpdump`, le point signifie le drapeau ACK.
3. L'option `-M do` positionne le drapeau DF (interdiction de fragmenter) ; 1472 octets de données + 8 d'en-tête ICMP + 20 d'en-tête IP = **1500 octets**. Si le paquet passe, le MTU du chemin est au moins de 1500 ; sinon, on obtient « message too long » ou un message ICMP « fragmentation needed ».
4. `ss -ltn | grep 8080` ne montre plus rien : le port n'est plus en écoute. Un `curl` obtient alors « Connection refused » (le noyau répond par un `RST`). Brièvement, des connexions fermées peuvent rester en `TIME-WAIT`.

## Travail 09.4 : diagnostic sous Windows

### Exemple de relevé

| Élément | Exemple de valeur |
|---|---|
| Adresse IPv4, masque, passerelle | `192.168.10.54`, `255.255.255.0`, `192.168.10.1` |
| Serveur DHCP et durée du bail | `192.168.10.1` ; bail obtenu et expirant (champs de `ipconfig /all`) |
| Adresse MAC et vitesse | `00-00-5E-00-53-0A` ; `1 Gbps` (`Get-NetAdapter`) |
| Sauts vers `8.8.8.8` | Dépend du réseau |
| `TcpTestSucceeded` | `True` si le port est joignable |
| Connexion établie | par exemple PID 4120, port distant 443 |

### Réponses aux questions

1. `TcpTestSucceeded : True` signifie que la **poignée de main TCP** a abouti vers ce port : le service écoute et le chemin le laisse passer. Un `ping` ne teste que l'ICMP et la couche 3 : il peut réussir alors que le service est en panne, ou échouer alors que le service fonctionne (ICMP filtré).
2. Dans `route print -4`, la ligne dont la destination est `0.0.0.0` et le masque `0.0.0.0` est la route par défaut ; sa passerelle est la passerelle du poste, et sa métrique (par exemple 25 ou 281) départage plusieurs routes par défaut, la plus faible l'emportant.
3. `Get-NetNeighbor` remplace `arp -a` ; `Get-NetIPConfiguration` (ou `Get-NetIPAddress`) remplace `ipconfig /all`.
4. `ipconfig /flushdns` vide le **cache DNS du poste**. On l'emploie après un changement d'enregistrement DNS (nouvelle adresse d'un serveur) quand le poste utilise encore l'ancienne, ou pour écarter un cache corrompu lors d'un diagnostic.

## Travail 09.5 : capture et analyse avec Wireshark

### Éléments à relever

| Protocole | Ce qu'il faut voir |
|---|---|
| ARP | Requête : MAC destination `ff:ff:ff:ff:ff:ff`, « Who has 192.168.10.1 ? Tell 192.168.10.54 » ; réponse unicast avec la MAC de la passerelle |
| DHCP | Quatre paquets : Discover, Offer, Request, ACK ; ports UDP 68 et 67 ; options 1 (masque), 3 (passerelle), 6 (DNS), 51 (durée du bail) |
| DNS | Requête UDP vers le port 53 (port source éphémère), réponse avec les enregistrements A ; identifiant de transaction identique |
| ICMP | `Echo (ping) request` type 8 puis `Echo (ping) reply` type 0 ; TTL de la réponse |
| TCP | SYN, SYN-ACK, ACK ; numéros de séquence initiaux aléatoires ; option MSS (1460) dans le SYN |
| HTTP | Requête `GET / HTTP/1.1` avec `Host`, réponse `HTTP/1.1 200 OK`, contenu lisible |

### Réponses aux questions

1. **DISCOVER** : source `0.0.0.0` (le client n'a pas d'adresse), destination `255.255.255.255`. **OFFER** : source l'adresse du serveur DHCP, destination `255.255.255.255` ou l'adresse proposée, selon le drapeau de diffusion du client.
2. La MAC de destination d'une requête ARP est **`ff:ff:ff:ff:ff:ff`** (broadcast). Dans le champ « cible » de la requête, l'adresse MAC cible est mise à `00:00:00:00:00:00` (inconnue) et l'adresse IP cible est celle recherchée.
3. Le délai est généralement de quelques millisecondes (visible en ajoutant la colonne *Time delta displayed*) ; le port source est un port **éphémère** (supérieur à 1024), le port destination est 53.
4. En HTTP non chiffré, l'URL, les en-têtes, les cookies et le contenu de la page, y compris d'éventuels mots de passe de formulaire, sont lisibles par quiconque capture le trafic. HTTPS chiffre tout cela : seules restent visibles les adresses IP, les ports, le nom du serveur demandé (SNI, sauf chiffrement ECH) et la taille des échanges.

## Travail 09.6 : projet de synthèse : le réseau d'une PME (Packet Tracer)

### Plan d'adressage VLSM

| Besoin | Hôtes | Préfixe | Réseau | Masque | Plage utilisable | Broadcast | Passerelle |
|---|---|---|---|---|---|---|---|
| Postes (VLAN 10) | 120 | /25 (126) | `10.20.0.0/25` | `255.255.255.128` | `10.20.0.1` à `10.20.0.126` | `10.20.0.127` | `10.20.0.1` |
| Invités (VLAN 20) | 60 | /26 (62) | `10.20.0.128/26` | `255.255.255.192` | `10.20.0.129` à `10.20.0.190` | `10.20.0.191` | `10.20.0.129` |
| Serveurs (VLAN 30) | 30 | /27 (30) | `10.20.0.192/27` | `255.255.255.224` | `10.20.0.193` à `10.20.0.222` | `10.20.0.223` | `10.20.0.193` |
| Administration (VLAN 99) | 10 | /28 (14) | `10.20.0.224/28` | `255.255.255.240` | `10.20.0.225` à `10.20.0.238` | `10.20.0.239` | `10.20.0.225` |
| Liaison routeur-pare-feu | 2 | /30 | `10.20.0.240/30` | `255.255.255.252` | `10.20.0.241` à `10.20.0.242` | `10.20.0.243` | - |

Contrôle : 128 + 64 + 32 + 16 + 4 = 244 adresses utilisées sur 256. Il reste `10.20.0.244` à `10.20.0.255` (12 adresses) pour d'autres liaisons point à point.

Remarque : le sous-réseau des serveurs n'a que 30 adresses utilisables pour 30 hôtes demandés ; il n'a donc **aucune marge** de croissance. Un dossier complet devrait le signaler et proposer un bloc plus large si le bloc `10.20.0.0/24` n'était pas la seule contrainte.

### Schéma

```mermaid
flowchart TB
    NET["Internet"] --- ISP["Routeur du fournisseur 203.0.113.1"]
    ISP --- EDGE["EDGE<br/>203.0.113.2/30<br/>NAT et ACL"]
    EDGE ---|"trunk 802.1Q<br/>VLAN 10, 20, 30, 99"| SW["Switch administrable"]
    SW --- P["VLAN 10 Postes<br/>10.20.0.0/25"]
    SW --- G["VLAN 20 Invités<br/>10.20.0.128/26"]
    SW --- S["VLAN 30 Serveurs<br/>10.20.0.192/27"]
    SW --- A["VLAN 99 Administration<br/>10.20.0.224/28"]
```

### Configuration de référence (extraits)

```text
EDGE(config)# interface GigabitEthernet0/0.10
EDGE(config-subif)# encapsulation dot1Q 10
EDGE(config-subif)# ip address 10.20.0.1 255.255.255.128
EDGE(config-subif)# ip nat inside
EDGE(config-subif)# ip helper-address 10.20.0.194
EDGE(config-subif)# exit
EDGE(config)# interface GigabitEthernet0/0.20
EDGE(config-subif)# encapsulation dot1Q 20
EDGE(config-subif)# ip address 10.20.0.129 255.255.255.192
EDGE(config-subif)# ip nat inside
EDGE(config-subif)# ip access-group INVITES-IN in
EDGE(config-subif)# exit
EDGE(config)# interface GigabitEthernet0/0.30
EDGE(config-subif)# encapsulation dot1Q 30
EDGE(config-subif)# ip address 10.20.0.193 255.255.255.224
EDGE(config-subif)# ip nat inside
EDGE(config-subif)# exit
EDGE(config)# interface GigabitEthernet0/0.99
EDGE(config-subif)# encapsulation dot1Q 99
EDGE(config-subif)# ip address 10.20.0.225 255.255.255.240
EDGE(config-subif)# ip nat inside
EDGE(config-subif)# exit
EDGE(config)# interface GigabitEthernet0/1
EDGE(config-if)# ip address 203.0.113.2 255.255.255.252
EDGE(config-if)# ip nat outside
EDGE(config)# ip route 0.0.0.0 0.0.0.0 203.0.113.1
EDGE(config)# ip access-list standard NAT-ACL
EDGE(config-std-nacl)# permit 10.20.0.0 0.0.0.255
EDGE(config-std-nacl)# exit
EDGE(config)# ip nat inside source list NAT-ACL interface GigabitEthernet0/1 overload
EDGE(config)# ip nat inside source static tcp 10.20.0.194 443 203.0.113.2 443
```

Dans cet exemple, le serveur DHCP est dans le VLAN 30 (adresse statique `10.20.0.194`) ; si le DHCP est porté par le routeur, on crée des pools et on supprime le relais.

```text
EDGE(config)# ip access-list extended INVITES-IN
EDGE(config-ext-nacl)# permit udp any any eq 67
EDGE(config-ext-nacl)# permit udp any host 10.20.0.194 eq 53
EDGE(config-ext-nacl)# deny ip 10.20.0.128 0.0.0.63 10.20.0.0 0.0.0.255
EDGE(config-ext-nacl)# permit ip 10.20.0.128 0.0.0.63 any

EDGE(config)# ip access-list extended ADMIN-SSH
EDGE(config-ext-nacl)# permit tcp 10.20.0.224 0.0.0.15 any eq 22
EDGE(config-ext-nacl)# deny ip any any log
EDGE(config)# line vty 0 4
EDGE(config-line)# transport input ssh
EDGE(config-line)# access-class ADMIN-SSH in
EDGE(config-line)# login local
```

Le premier `permit` de l'ACL invités (DHCP) autorise le DISCOVER ; sans lui, les invités n'obtiendraient pas d'adresse. L'ACL `ADMIN-SSH` sur les lignes VTY limite l'accès SSH aux seules adresses du VLAN 99.

Durcissement du switch (voir l'exercice 07.6) : ports inutilisés éteints et placés dans un VLAN poubelle, sécurité de port et BPDU guard sur les ports d'accès, `service password-encryption`, bannière d'avertissement, SSH version 2 uniquement.

### Plan de tests (exemple)

| N° | Test | Résultat attendu |
|---|---|---|
| 1 | Adresse obtenue par un poste du VLAN 10 | `10.20.0.x`, passerelle `10.20.0.1` |
| 2 | `ping` entre deux postes du VLAN 10 | Réussi |
| 3 | `ping` d'un poste vers le serveur `10.20.0.194` | Réussi (routage inter-VLAN) |
| 4 | `ping` d'un poste vers `8.8.8.8` | Réussi (PAT) |
| 5 | Invité : adresse obtenue | `10.20.0.129+`, passerelle `10.20.0.129` |
| 6 | Invité vers un poste du VLAN 10 | Refusé (ACL) |
| 7 | Invité vers Internet | Réussi |
| 8 | SSH depuis le VLAN 99 vers EDGE | Réussi |
| 9 | SSH depuis le VLAN 10 vers EDGE | Refusé |
| 10 | `http`/`https` depuis l'extérieur vers `203.0.113.2:443` | Page du serveur affichée (redirection) |
| 11 | `show ip nat translations` | Entrées PAT pour les postes, entrée statique pour le serveur |
| 12 | Débrancher un poste et le rebrancher sur un port d'un autre VLAN | Adresse du nouveau VLAN obtenue |

### Fiche de sécurité (contenu attendu)

| Mesure | Détail |
|---|---|
| Accès d'administration | SSH version 2 seul, Telnet désactivé, ACL sur les lignes VTY, comptes nominatifs |
| Mots de passe | `enable secret`, `service password-encryption`, longueur et unicité |
| Ports | Ports inutilisés éteints, VLAN natif inutilisé (999), trunks limités aux VLAN utiles |
| Protection de la couche 2 | Sécurité de port, BPDU guard, PortFast sur les ports d'accès |
| Filtrage | ACL invités, politique de moindre privilège entre VLAN |
| Journalisation | Heure synchronisée (NTP), journaux vers un serveur `syslog` |

### Grille d'évaluation

La grille de l'énoncé s'applique. Points de vigilance fréquents : chevauchement des sous-réseaux, passerelle hors du sous-réseau, ACL placée dans le mauvais sens ou dans le mauvais ordre, `deny` implicite oubliant le DHCP, absence de route par défaut, redirection de port sans autorisation dans l'ACL entrante.
