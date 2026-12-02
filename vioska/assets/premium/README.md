# Direction artistique — royaume médiéval
Objectif : un royaume agréable à contempler, pas un assemblage de modèles génériques. Sélection indépendante du jeu Vioska.

## Import réellement effectué
- medieval-fortifications/ : 3 FBX (tour ronde couverte, porte fortifiée, mur droit) et licence CC0, extraits du dépôt officiel danielgruginski/MedievalVillageKit au commit 80e0952f6f2b52dcf292c7fbd32fc2be85f9eb01. Import et qualité visuelle à tester dans Godot.
- medieval-village-kit/ : sous-module du même dépôt, contenant ressources et générateurs Blender, projet Godot et Unity. Télécharger avec git submodule update --init --recursive. Ne pas confondre le dépôt source avec l'archive de distribution complète.
- Le créateur indique que les modèles sont générés procéduralement par scripts écrits avec Claude. Le port Godot est en C# et n'a pas été testé manuellement ; vérifier les matériaux et préférer les ressources natives/GDScript pour notre jeu Android si nécessaire.

## Packs complémentaires à télécharger
| Pack | Source | Licence / limites |
|---|---|---|
| Medieval Village & Dungeon Kit | https://algumacoisaqq.itch.io/medieval-village-dungeon-kit | CC0, projet Godot 4.7 .NET, environ 550 pièces de village, port et autres catégories ; pas de LOD complet |
| Seahill Towns | https://seehiong.itch.io/seahill-towns | CC0, 88 GLB, 139 MB, scène Godot, prix libre |
| Stylized Nature MegaKit | https://quaternius.com/packs/stylizednaturemegakit | CC0, édition standard gratuite partielle ; shaders avancés dans édition payante |
| Stylized Water | https://godotlearning.com/shaders/stylized-water | CC0, Godot 4.7, Mobile/Compatibility, ZIP 533 KB |
| Medieval Village (Vinish) | https://vinish.dev/free-3d-models/medieval-village | CC BY 4.0, 14 GLB, crédit obligatoire et modifications à indiquer |
| Medieval Red Brick | https://polyhaven.com/a/medieval_red_brick | CC0, télécharger en 1K ou 2K, harmoniser avec style |
| Cobblestone Floor 001 | https://polyhaven.com/a/cobblestone_floor_001 | CC0, textures PBR, mêmes précautions |

Ces packs complémentaires ne sont pas encore copiés dans le dépôt. WildWoods Forest Lite exclu de la redistribution publique : licence interdisant le partage des modèles bruts.

## Validation visuelle avant généralisation
Créer une scène de référence jouable : rivière, pont, moulin, maisons, marché, château, forêt, villageois, animaux. Tester trois éclairages (matin, coucher de soleil, nuit). Choisir une seule famille architecturale principale après comparaison de rendus réels. Les autres packs ne complètent que les pièces compatibles. Palette naturelle, silhouettes lisibles, ombres de contact, animations d'ambiance. Aucun filtre ne compense un modèle médiocre.

## Android
Mesurer temps CPU/GPU, mémoire et fluidité sur appareil réel. Cible 60 FPS (16,7 ms), repli 30 FPS (33,3 ms). Instancier la végétation, limiter les ombres et lumières dynamiques, LOD et atlas, compression ETC2/ASTC selon appareil, profil de qualité réglable. Les captures doivent venir du moteur, sans retouche trompeuse. Ce sont des objectifs et non des résultats de test.
