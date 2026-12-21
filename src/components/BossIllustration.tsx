import { useEffect, useState } from 'react';
import { motion } from 'motion/react';
import { CategoryId, CommanderAvatarId } from '../types/quiz';

interface BossIllustrationProps {
  categoryId: CategoryId;
  className?: string;
  isHit?: boolean;
  isAttacking?: boolean;
}

export const BOSS_IMAGE_PATHS: Record<CategoryId, string> = {
  fundamentos: '/src/assets/images/gail_boss_data_golem_1796239915292.jpg',
  modelos: '/src/assets/images/gail_boss_chimera_1796239380399.jpg',
  prompts_workspace: '/src/assets/images/gail_boss_zeroshot_oracle_1796239916487.jpg',
  rag_embasamento: '/src/assets/images/gail_boss_rag_specter_1796239916560.jpg',
  agentes: '/src/assets/images/gail_boss_agent_archon_1796239380563.jpg',
  cloud_mlops: '/src/assets/images/gail_boss_vertex_colossus_1796239381166.jpg',
  etica_seguranca: '/src/assets/images/gail_boss_saif_sentinel_1796239917517.jpg',
};

export const HERO_IMAGE_PATH = '/src/assets/images/gail_hero_avatar_1796239378577.jpg';

export interface CommanderAvatarOption {
  id: CommanderAvatarId;
  name: string;
  archetype: string;
  imagePath: string;
  accentHex: string;
}

export const COMMANDER_AVATARS: CommanderAvatarOption[] = [
  {
    id: 'paladino_neural',
    name: 'Paladino Neural',
    archetype: 'Explorador de Fundamentos & IA',
    imagePath: '/src/assets/images/gail_hero_avatar_1796239378577.jpg',
    accentHex: '#38BDF8',
  },
  {
    id: 'arquiteta_quantica',
    name: 'Arquiteta Quântica',
    archetype: 'Especialista em Modelos Gemini',
    imagePath: '/src/assets/images/avatar_arquiteta_quantica_1796320942578.jpg',
    accentHex: '#34D399',
  },
  {
    id: 'mago_prompts',
    name: 'Arcanista de Prompts',
    archetype: 'Mestre do AI Studio & RAG',
    imagePath: '/src/assets/images/avatar_mago_prompts_1796320944223.jpg',
    accentHex: '#FBBF24',
  },
  {
    id: 'estrategista_vertex',
    name: 'Estrategista Vertex',
    archetype: 'Líder Executivo de Agentes',
    imagePath: '/src/assets/images/avatar_estrategista_vertex_1796320945452.jpg',
    accentHex: '#10B981',
  },
  {
    id: 'guardia_saif',
    name: 'Guardiã Aegis SAIF',
    archetype: 'Defensora de Ética & Segurança',
    imagePath: '/src/assets/images/avatar_guardia_saif_1796320946160.jpg',
    accentHex: '#2DD4BF',
  },
  {
    id: 'engenheiro_tensor',
    name: 'Guardião Tensor TPU',
    archetype: 'Engenheiro Cloud & MLOps',
    imagePath: '/src/assets/images/avatar_engenheiro_tensor_1796320946241.jpg',
    accentHex: '#FB923C',
  },
];

export const COMMANDER_AVATAR_BY_ID: Record<
  CommanderAvatarId,
  CommanderAvatarOption
> = {
  paladino_neural: COMMANDER_AVATARS[0],
  arquiteta_quantica: COMMANDER_AVATARS[1],
  mago_prompts: COMMANDER_AVATARS[2],
  estrategista_vertex: COMMANDER_AVATARS[3],
  guardia_saif: COMMANDER_AVATARS[4],
  engenheiro_tensor: COMMANDER_AVATARS[5],
};

export function getCommanderAvatarOption(
  avatarId?: CommanderAvatarId
): CommanderAvatarOption {
  if (avatarId && COMMANDER_AVATAR_BY_ID[avatarId]) {
    return COMMANDER_AVATAR_BY_ID[avatarId];
  }
  return COMMANDER_AVATARS[0];
}

export function BossIllustration({
  categoryId,
  className = 'w-20 h-20',
  isHit = false,
  isAttacking = false,
}: BossIllustrationProps) {
  const [imgError, setImgError] = useState(false);

  useEffect(() => {
    setImgError(false);
  }, [categoryId]);

  const imgSrc = BOSS_IMAGE_PATHS[categoryId];

  return (
    <motion.div
      animate={
        isHit
          ? { x: [0, 10, -8, 6, 0], scale: [1, 0.88, 1.03, 1], rotate: [0, 6, -5, 0] }
          : isAttacking
          ? { x: [0, -18, 4, 0], scale: [1, 1.14, 1] }
          : { y: [0, -4, 0] }
      }
      transition={
        isHit || isAttacking
          ? { duration: 0.42, ease: 'easeOut' }
          : { duration: 3.4, repeat: Infinity, ease: 'easeInOut' }
      }
      className={`relative overflow-hidden rounded-2xl border-2 border-amber-400/70 bg-slate-950 shadow-xl ${className}`}
    >
      {imgSrc && !imgError ? (
        <>
          <img
            src={imgSrc}
            alt={`Guardião ${categoryId}`}
            referrerPolicy="no-referrer"
            onError={() => setImgError(true)}
            className={`h-full w-full object-cover transition-all duration-200 ${
              isHit ? 'brightness-150 saturate-150' : ''
            }`}
          />
          {isHit && (
            <div className="absolute inset-0 bg-amber-300/45 mix-blend-screen" />
          )}
        </>
      ) : (
        <svg viewBox="0 0 120 120" className="w-full h-full" fill="none">
          <rect width="120" height="120" fill="#0F172A" />
          <polygon
            points="60,14 100,36 100,84 60,106 20,84 20,36"
            fill="#1E293B"
            stroke="#38BDF8"
            strokeWidth="3.5"
          />
          <circle cx="60" cy="60" r="18" fill="#F59E0B" />
        </svg>
      )}
    </motion.div>
  );
}

export function ExplorerAvatar({
  avatarId,
  className = 'w-16 h-16',
  isAttacking = false,
  isHit = false,
}: {
  avatarId?: CommanderAvatarId;
  className?: string;
  isAttacking?: boolean;
  isHit?: boolean;
}) {
  const [imgError, setImgError] = useState(false);
  const avatarOption = getCommanderAvatarOption(avatarId);

  useEffect(() => {
    setImgError(false);
  }, [avatarId]);

  return (
    <motion.div
      animate={
        isAttacking
          ? { x: [0, 18, -3, 0], scale: [1, 1.12, 1] }
          : isHit
          ? { x: [0, -10, 8, -5, 0], scale: [1, 0.92, 1] }
          : { y: [0, -3, 0] }
      }
      transition={
        isAttacking || isHit
          ? { duration: 0.4, ease: 'easeOut' }
          : { duration: 3.6, repeat: Infinity, ease: 'easeInOut' }
      }
      className={`relative overflow-hidden rounded-2xl border-2 shadow-xl ${className}`}
      style={{ borderColor: avatarOption.accentHex }}
    >
      {!imgError ? (
        <img
          src={avatarOption.imagePath}
          alt={avatarOption.name}
          referrerPolicy="no-referrer"
          onError={() => setImgError(true)}
          className="h-full w-full object-cover"
        />
      ) : (
        <svg viewBox="0 0 100 100" className="w-full h-full" fill="none">
          <rect width="100" height="100" fill="#0F172A" />
          <path d="M26 78 C26 62 74 62 74 78" fill="#0284C7" />
          <circle cx="50" cy="42" r="18" fill="#1E293B" stroke="#7DD3FC" strokeWidth="2.5" />
          <rect x="38" y="37" width="24" height="9" rx="4.5" fill="#38BDF8" />
        </svg>
      )}
      {isHit && <div className="absolute inset-0 bg-rose-500/45 mix-blend-screen" />}
    </motion.div>
  );
}
