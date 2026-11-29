import type { HeroDefinition, MonsterDefinition, Rarity, Slot } from './types'

export const HEROES: Record<string, HeroDefinition> = {
  guardian: {
    id: 'guardian',
    name: 'Gardien',
    role: 'Linha de frente',
    maxHp: 135,
    attack: 13,
    attackSpeed: 1.35,
    defense: 6,
    skill: { name: 'Escudo Solar', cooldown: 8, power: 34, kind: 'damage' },
  },
  sharpshot: {
    id: 'sharpshot',
    name: 'Archère',
    role: 'Dano rapido',
    maxHp: 82,
    attack: 18,
    attackSpeed: 0.85,
    defense: 2,
    skill: { name: 'Rajada Lunar', cooldown: 6, power: 46, kind: 'damage' },
  },
  oracle: {
    id: 'oracle',
    name: 'Oracle',
    role: 'Cura e suporte',
    maxHp: 95,
    attack: 8,
    attackSpeed: 1.55,
    defense: 3,
    skill: { name: 'Pulso Vital', cooldown: 7, power: 32, kind: 'heal' },
  },
}

export const MONSTERS: MonsterDefinition[] = [
  { id: 'mossling', name: 'Mousselet', maxHp: 52, attack: 5, gold: 7, xp: 9 },
  { id: 'thorn_imp', name: 'Diablotin épineux', maxHp: 76, attack: 7, gold: 10, xp: 13 },
  { id: 'cinder_bat', name: 'Chauve-souris cendrée', maxHp: 61, attack: 9, gold: 12, xp: 14 },
  { id: 'old_golem', name: 'Golem antique', maxHp: 145, attack: 11, gold: 20, xp: 26 },
]

export const RARITIES: Rarity[] = [
  'common',
  'uncommon',
  'rare',
  'epic',
  'mythic',
  'relic',
  'astral',
  'cosmic',
]

export const RARITY_COLORS: Record<Rarity, string> = {
  common: '#d8d3c7',
  uncommon: '#72d66b',
  rare: '#67a8ff',
  epic: '#b06cff',
  mythic: '#ffb04f',
  relic: '#ff5b5b',
  astral: '#5ff1e8',
  cosmic: '#f8f06a',
}

export const SLOT_NAMES: Record<Slot, string> = {
  weapon: 'Arme',
  helm: 'Casque',
  armor: 'Armure',
  boots: 'Bottes',
  charm: 'Amulette',
  ring: 'Anneau',
}

export const ITEM_NAMES: Record<Slot, string[]> = {
  weapon: ['Lame', 'Arc', 'Bâton', 'Hache'],
  helm: ['Capuche', 'Casque', 'Couronne', 'Masque'],
  armor: ['Tunique', 'Cuirasse', 'Manteau', 'Plastron'],
  boots: ['Bottes', 'Jambières', 'Sandales', 'Souliers'],
  charm: ['Talismã', 'Médaillon', 'Cristal', 'Insigne'],
  ring: ['Anneau', 'Sceau', 'Alliance', 'Lien'],
}
