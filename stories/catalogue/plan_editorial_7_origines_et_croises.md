# **Plan Éditorial — 7 Épisodes Origine \+ Épisodes Croisés (Crossovers)**

Collection Trilingue (Français LTR • Anglais LTR • Arabe Vocalisé 100% Tashkeel RTL)

*Spécifications : 0–3 ans \| Format carré 8.5" × 8.5" \| 24 pages POD \| Application Flutter \| Jeu 3D Godot/Blender*  
\|---\|---\|---\|

# **Phase 1 : Les 7 Histoires « Origine / Portrait »**

| Épisode | Personnage vedette | Titre Français (Maître LTR) | English Title (LTR) | العنوان العربي (100% Tashkeel, RTL) | Ce que l'enfant découvre |
| :---- | :---- | :---- | :---- | ----: | :---- |
| Origine 01 | Rémi (رِيمِي) | Rémi et son Petit Manteau | Rémi and His Little Coat | رِيمِي وَمِعْطَفُهُ الصَّغِيرُ | Le renard curieux, son flair et son nœud papillon bleu sarcelle (\#3B7A8C). |
| Origine 02 | Bao (بَاوْ) | Bao et le Croissant Tout Chaud | Bao and the Warm Croissant | بَاوْ وَالْكُرُوَاسَانُ الدَّافِئُ | Le panda gourmand devant la boulangerie Le Petit Délice. |
| Origine 03 | Coco (كُوكُو) | Coco et la Grande Flaque | Coco and the Big Puddle | كُوكُو وَالْبِرْكَةُ الْكَبِيرَةُ | Le crocodile joyeux qui adore l'eau et son écharpe moutarde (\#F7C948). |
| Origine 04 | Hippo-Bop (هِيبُو بُوبْ) | Hippo-Bop et les Bulles Douces | Hippo-Bop and the Soft Bubbles | هِيبُو بُوبْ وَالْفُقَّاعَاتُ النَّاعِمَةُ | L'hippopotame calme, son béret gris-bleu (\#6C849A) et son rituel du bain. |
| Origine 05 | Pipo (بِيبُو) | Pipo et le Bouton Qui Brille | Pipo and the Shiny Button | بِيبُو وَالزِّرُّ اللَّامِعُ | La pie farceuse qui aime collectionner les objets brillants sur les toits. |
| Origine 06 | Gaston (غَاسْتُونْ) | Gaston et le Banc du Parc | Gaston and the Park Bench | غَاسْتُونُ وَمَقْعَدُ الْحَدِيقَةِ | Le pigeon pressé qui veille sur le Parc Monceau en roucoulant. |
| Origine 07 | Gigi (جِيجِي) | Gigi Touche les Nuages | Gigi Touches the Clouds | جِيجِي تَلْمِسُ السَّحَابَ | La grande girafe toute douce au nœud rouge corail (\#E6534B) qui aide tout le monde en hauteur. |

# **Phase 2 : Les Épisodes « Mélangés » (Crossovers — Duos, Trios & Toute la bande)**

## **Duos & Trios**

* **Rémi et le Croissant Volé** : Rémi \+ Bao \+ Pipo \+ Gaston (caméos Coco, Hippo-Bop).  
* **Le Bain Géant d'Hippo-Bop** : Rémi \+ Hippo-Bop \+ Coco (caméos Gaston, Bao).  
* **Le Chapeau Qui S'Envole** : Rémi \+ Hippo-Bop \+ Gaston (avec Gigi pouvant rattraper le béret en haut d'un arbre).  
* **Le Trésor Brillant de Pipo** : Rémi \+ Pipo \+ Gaston \+ Bao.  
* **Cache-Cache à la Boulangerie** : Rémi \+ Bao \+ Pipo (caméo Gaston).  
* **La Danse de la Pluie de Coco** : Rémi \+ Coco \+ Hippo-Bop (caméo Bao).  
* **Gaston a Perdu sa Voix** : Rémi \+ Gaston \+ Coco (caméo Pipo).  
* **Le Train de Nuit d'Hippo-Bop** : Rémi \+ Hippo-Bop \+ Bao (caméo Coco).  
* **Les Feuilles Qui Chatouillent** : Rémi \+ Bao \+ Coco (caméo Pipo).

## **Grands rassemblements (Toute la bande réunie — 7 amis)**

* **Le Pique-Nique Farfelu de Bao**  
* **Le Manège des Amis**  
* **La Neige sur les Toits de Paris**  
* **Le Gâteau Géant de Rémi**

# **Feuille de route multi-streams (Mise à jour des autres flux)**

* **Stream Impression POD (KDP / IngramSpark)** : Exporter PDF/X-1a 300 DPI CMJN (0.125" bleed, zéro texte dans l'image), attribuer 3 ISBN-13 par album (FR LTR, EN LTR, AR RTL), relire le Tashkeel arabe avec un relecteur natif.  
* **Stream App Mobile Flutter** : Mettre à jour les fichiers JSON (`story_XX_manifest.json`) avec les textes FR/EN/AR, chemins audio et déclencheurs de tap (dont `neck_stretch_peek` pour Gigi).  
* **Stream Audio & Voix Off** : Enregistrer les voix off FR/EN/AR et bruitages signatures (`remi_giggle.mp3`, `gigi_giggle.mp3`, `coco_splash.mp3`, `hippo_snore_bubble.mp3`, `bao_munch.mp3`, `pipo_chirp.mp3`, `gaston_coo.mp3`).  
* **Stream 3D & Jeu (Blender \+ Godot 4 / Antigravity)** : Modéliser/rigger les 7 personnages en `.glb` (+Y Up, animations NLA intégrées), importer dans `remi_antigravity/assets/`, connecter avec `story_loader.gd`.  
* **Stream GitHub & Sauvegarde** : Télécharger `remi_antigravity` en local sur MacBook Pro M2, initialiser Git \+ Git LFS (`*.blend`, `*.glb`, `*.jpg`, `*.png`, `*.gif`, `*.mp4`) et pousser vers le dépôt privé GitHub.

