# Nouvelle direction : RTS médiéval Android
Décision du 2 décembre 2026 : remplacer le concept de gestion persistante inspiré de Vioska par un vrai RTS inspiré de la profondeur d'Age of Empires II. Le nom, les illustrations, les modèles, le son, les campagnes, les cartes et le code doivent être originaux ou sous licence compatible ; aucune affiliation à la franchise.

## Piliers
- Parties en temps réel sur une carte commune, économie active, exploration, développement et armées contrôlables. Pas d'attente hors partie, de pay-to-win ou de résolution automatique obligatoire.
- Quatre ressources : nourriture, bois, pierre, or. Villageois assignables individuellement, déplacements, récolte, dépôt, construction, réparation.
- Quatre périodes technologiques, bâtiments et unités débloqués progressivement, styles architecturaux cohérents, arbres technologiques propres aux civilisations.
- Brouillard de guerre, minimap, relief, rivières, forêts et gisements. Placement libre sous contraintes de terrain, navigation et occupation.
- Combat en temps réel dans le même monde que l'économie, formations, groupes, ordres, contre-unités, engins de siège, navires à terme. La représentation stickman n'est plus le choix par défaut ; privilégier unités 3D lisibles et animées, à confirmer avec le propriétaire.
- Solo contre IA, escarmouches, puis multijoueur ; campagnes originales et éditeur de scénarios ultérieurement.

## Android / Godot
- Caméra oblique 3D, zoom tactile, déplacement à deux doigts ou par glissement selon mode, sélection individuelle et rectangle tactile, raccourcis de groupes, actions contextuelles, minimap interactive. Aucun mécanisme de base ne doit exiger une souris.
- Simulation à pas fixe découplée du rendu. Commandes horodatées, sauvegardes et replays reproductibles ; valider la déterminisme avant tout lockstep réseau. Navigation mutualisée, index spatial, mises à jour distribuées, instanciation des éléments statiques et LOD.
- Qualité visuelle cible : captures de Vioska comme référence de finition, sans reprendre ses ressources propriétaires. Village texturé, ombres, feuillage, terrains organiques, eau et personnages animés. Éviter les placeholders dans les versions livrées.
- Les objectifs de fluidité ne sont pas des mesures : tester 30/60 FPS et budgets d'unités sur Android réel.

## Ordre proposé de réalisation
1. Vertical slice : une carte, une civilisation, deux camps, villageois fonctionnels, quatre ressources, construction, sélection et ordres tactiles, brouillard et victoire/défaite.
2. Quatre périodes, progression économique et technologique, unités et bâtiments variés, IA capable de terminer une partie.
3. Finition graphique et sonore, tests de charge à 50/100/200 unités par camp, sauvegarde/reprise, menus.
4. Escarmouches configurables, civilisations originales équilibrées, cartes procédurales.
5. Multijoueur après validation de la simulation et de la synchronisation, puis campagnes.

## Références de conception
- https://www.ageofempires.com/learn-to-play/getting-started-aoe2/
- https://www.ageofempires.com/learn-to-play/control-resources-aoe2/
- https://www.ageofempires.com/learn-to-play/civilizations-game-modes-aoe2/
- Catalogue d'assets existant : assets/medieval-pack-catalog.md et assets/premium/vioska-visual-reference.md. Il faut maintenant le compléter avec des unités animées, animations de travail et de combat, engins de siège, bateaux, bâtiments par époque et icônes originales. Les catalogues ne constituent pas une importation complète.
