import { useEffect, useRef } from 'react';
import { FinisherEffectType } from '../utils/questionMonsters';

export interface CombatVfxBurst {
  id: number;
  kind: 'hero_strike' | 'overclock_crit' | 'boss_counter' | 'shield_parry' | 'victory';
  accentColor: string;
  finisherType?: FinisherEffectType;
}

interface Particle {
  x: number;
  y: number;
  vx: number;
  vy: number;
  size: number;
  alpha: number;
  decay: number;
  color: string;
  shape: 'circle' | 'shard' | 'spark' | 'confetti';
  rotation: number;
  vRot: number;
  gravity: number;
}

interface Shockwave {
  x: number;
  y: number;
  radius: number;
  maxRadius: number;
  alpha: number;
  color: string;
  lineWidth: number;
}

interface BeamEffect {
  fromX: number;
  fromY: number;
  toX: number;
  toY: number;
  alpha: number;
  color: string;
  width: number;
  jagged: boolean;
}

interface CombatVfxOverlayProps {
  burst: CombatVfxBurst | null;
  crisisDangerActive?: boolean;
}

export function CombatVfxOverlay({
  burst,
  crisisDangerActive = false,
}: CombatVfxOverlayProps) {
  const canvasRef = useRef<HTMLCanvasElement | null>(null);
  const particlesRef = useRef<Particle[]>([]);
  const wavesRef = useRef<Shockwave[]>([]);
  const beamsRef = useRef<BeamEffect[]>([]);
  const flashRef = useRef<{ alpha: number; color: string }>({ alpha: 0, color: '#ffffff' });
  const rafRef = useRef<number | null>(null);

  useEffect(() => {
    const canvas = canvasRef.current;
    if (!canvas) return;
    const resize = () => {
      const parent = canvas.parentElement;
      if (!parent) return;
      const dpr = Math.min(window.devicePixelRatio || 1, 2);
      const rect = parent.getBoundingClientRect();
      canvas.width = Math.max(1, Math.floor(rect.width * dpr));
      canvas.height = Math.max(1, Math.floor(rect.height * dpr));
      const ctx = canvas.getContext('2d');
      if (ctx) {
        ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      }
    };
    resize();
    window.addEventListener('resize', resize);
    return () => window.removeEventListener('resize', resize);
  }, []);

  useEffect(() => {
    if (!burst) return;
    const prefersReduced =
      typeof window !== 'undefined' &&
      window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    if (prefersReduced) return;

    const canvas = canvasRef.current;
    if (!canvas) return;
    const rect = canvas.getBoundingClientRect();
    const w = rect.width || 800;
    const h = rect.height || 180;

    const heroX = w * 0.16;
    const heroY = h * 0.5;
    const bossX = w * 0.84;
    const bossY = h * 0.5;
    const centerX = w * 0.5;
    const centerY = h * 0.5;

    const spawnParticles = (
      ox: number,
      oy: number,
      count: number,
      colors: string[],
      speedRange: [number, number],
      shape: Particle['shape'],
      gravity = 0.09
    ) => {
      for (let i = 0; i < count; i += 1) {
        const angle = Math.random() * Math.PI * 2;
        const speed = speedRange[0] + Math.random() * (speedRange[1] - speedRange[0]);
        particlesRef.current.push({
          x: ox + (Math.random() - 0.5) * 16,
          y: oy + (Math.random() - 0.5) * 16,
          vx: Math.cos(angle) * speed,
          vy: Math.sin(angle) * speed - (shape === 'confetti' ? 3.5 : 0.6),
          size: shape === 'shard' ? 4 + Math.random() * 6 : 2.5 + Math.random() * 4.5,
          alpha: 1,
          decay: shape === 'confetti' ? 0.011 + Math.random() * 0.008 : 0.02 + Math.random() * 0.018,
          color: colors[i % colors.length],
          shape,
          rotation: Math.random() * Math.PI * 2,
          vRot: (Math.random() - 0.5) * 0.25,
          gravity,
        });
      }
    };

    if (burst.kind === 'hero_strike') {
      flashRef.current = { alpha: 0.28, color: burst.accentColor || '#34D399' };
      beamsRef.current.push({
        fromX: heroX,
        fromY: heroY,
        toX: bossX,
        toY: bossY,
        alpha: 1,
        color: burst.accentColor || '#38BDF8',
        width: 10,
        jagged: burst.finisherType === 'thunder_tensor',
      });
      wavesRef.current.push({
        x: bossX,
        y: bossY,
        radius: 12,
        maxRadius: 115,
        alpha: 0.95,
        color: burst.accentColor || '#34D399',
        lineWidth: 5,
      });
      spawnParticles(
        bossX,
        bossY,
        46,
        [burst.accentColor || '#34D399', '#FBBF24', '#FFFFFF', '#38BDF8'],
        [2.2, 8.5],
        'spark',
        0.12
      );
      spawnParticles(
        bossX,
        bossY,
        14,
        [burst.accentColor || '#34D399', '#F59E0B'],
        [1.8, 6.2],
        'shard',
        0.16
      );
    } else if (burst.kind === 'overclock_crit') {
      flashRef.current = { alpha: 0.45, color: '#FBBF24' };
      beamsRef.current.push(
        {
          fromX: heroX,
          fromY: heroY,
          toX: bossX,
          toY: bossY,
          alpha: 1,
          color: '#FBBF24',
          width: 16,
          jagged: false,
        },
        {
          fromX: heroX,
          fromY: heroY,
          toX: bossX,
          toY: bossY,
          alpha: 0.95,
          color: '#FFFFFF',
          width: 5,
          jagged: true,
        }
      );
      wavesRef.current.push(
        {
          x: bossX,
          y: bossY,
          radius: 10,
          maxRadius: 155,
          alpha: 1,
          color: '#FBBF24',
          lineWidth: 7,
        },
        {
          x: bossX,
          y: bossY,
          radius: 5,
          maxRadius: 110,
          alpha: 0.9,
          color: '#34D399',
          lineWidth: 4,
        }
      );
      spawnParticles(
        bossX,
        bossY,
        75,
        ['#FBBF24', '#34D399', '#FFFFFF', '#FB923C', burst.accentColor || '#38BDF8'],
        [3.0, 11.5],
        'spark',
        0.11
      );
      spawnParticles(
        bossX,
        bossY,
        20,
        ['#FBBF24', '#FFFFFF'],
        [2.5, 7.5],
        'shard',
        0.18
      );
    } else if (burst.kind === 'shield_parry') {
      flashRef.current = { alpha: 0.28, color: '#38BDF8' };
      const shieldX = w * 0.28;
      beamsRef.current.push({
        fromX: bossX,
        fromY: bossY,
        toX: shieldX,
        toY: heroY,
        alpha: 0.95,
        color: '#38BDF8',
        width: 9,
        jagged: true,
      });
      wavesRef.current.push({
        x: shieldX,
        y: heroY,
        radius: 14,
        maxRadius: 95,
        alpha: 0.95,
        color: '#38BDF8',
        lineWidth: 6,
      });
      spawnParticles(
        shieldX,
        heroY,
        42,
        ['#38BDF8', '#7DD3FC', '#FFFFFF'],
        [2.2, 7.2],
        'shard',
        0.08
      );
    } else if (burst.kind === 'boss_counter') {
      flashRef.current = { alpha: 0.36, color: '#F43F5E' };
      beamsRef.current.push({
        fromX: bossX,
        fromY: bossY,
        toX: heroX,
        toY: heroY,
        alpha: 1,
        color: '#F43F5E',
        width: 11,
        jagged: true,
      });
      wavesRef.current.push({
        x: heroX,
        y: heroY,
        radius: 12,
        maxRadius: 110,
        alpha: 0.95,
        color: '#F43F5E',
        lineWidth: 6,
      });
      spawnParticles(
        heroX,
        heroY,
        45,
        ['#F43F5E', '#FB7185', '#F97316', '#FFFFFF'],
        [2.0, 8.0],
        'spark',
        0.14
      );
    } else if (burst.kind === 'victory') {
      flashRef.current = { alpha: 0.3, color: '#FBBF24' };
      spawnParticles(
        centerX,
        centerY * 0.8,
        85,
        ['#FBBF24', '#34D399', '#38BDF8', '#FB923C', '#FFFFFF'],
        [2.5, 9.5],
        'confetti',
        0.16
      );
    }

    const startLoop = () => {
      if (rafRef.current !== null) return;
      const tick = () => {
        const ctx = canvas.getContext('2d');
        if (!ctx) {
          rafRef.current = null;
          return;
        }
        const curRect = canvas.getBoundingClientRect();
        ctx.clearRect(0, 0, curRect.width, curRect.height);

        // 1. Impact flash
        if (flashRef.current.alpha > 0.01) {
          ctx.save();
          ctx.globalAlpha = flashRef.current.alpha;
          ctx.fillStyle = flashRef.current.color;
          ctx.fillRect(0, 0, curRect.width, curRect.height);
          ctx.restore();
          flashRef.current.alpha *= 0.82;
        }

        // 2. Energy Beams
        ctx.save();
        ctx.globalCompositeOperation = 'lighter';
        beamsRef.current = beamsRef.current.filter((b) => b.alpha > 0.03);
        for (const b of beamsRef.current) {
          ctx.beginPath();
          ctx.moveTo(b.fromX, b.fromY);
          if (b.jagged) {
            const segments = 7;
            for (let s = 1; s < segments; s += 1) {
              const t = s / segments;
              const jx = b.fromX + (b.toX - b.fromX) * t;
              const jy = b.fromY + (b.toY - b.fromY) * t + (Math.random() - 0.5) * 34;
              ctx.lineTo(jx, jy);
            }
          } else {
            const midX = (b.fromX + b.toX) / 2;
            const midY = Math.min(b.fromY, b.toY) - 28;
            ctx.quadraticCurveTo(midX, midY, b.toX, b.toY);
          }
          ctx.lineTo(b.toX, b.toY);
          ctx.strokeStyle = b.color;
          ctx.lineWidth = b.width * b.alpha;
          ctx.lineCap = 'round';
          ctx.globalAlpha = b.alpha;
          ctx.shadowColor = b.color;
          ctx.shadowBlur = 18;
          ctx.stroke();
          b.alpha *= 0.86;
        }

        // 3. Shockwaves
        wavesRef.current = wavesRef.current.filter((sw) => sw.alpha > 0.03);
        for (const sw of wavesRef.current) {
          ctx.beginPath();
          ctx.arc(sw.x, sw.y, sw.radius, 0, Math.PI * 2);
          ctx.strokeStyle = sw.color;
          ctx.lineWidth = Math.max(1, sw.lineWidth * sw.alpha);
          ctx.globalAlpha = sw.alpha;
          ctx.shadowColor = sw.color;
          ctx.shadowBlur = 14;
          ctx.stroke();
          sw.radius += (sw.maxRadius - sw.radius) * 0.22;
          sw.alpha *= 0.88;
        }

        // 4. Particles
        particlesRef.current = particlesRef.current.filter((p) => p.alpha > 0.02);
        for (const p of particlesRef.current) {
          p.x += p.vx;
          p.y += p.vy;
          p.vx *= 0.96;
          p.vy = p.vy * 0.96 + p.gravity;
          p.rotation += p.vRot;
          p.alpha -= p.decay;

          ctx.save();
          ctx.globalAlpha = Math.max(0, p.alpha);
          ctx.translate(p.x, p.y);
          ctx.rotate(p.rotation);
          ctx.fillStyle = p.color;
          ctx.shadowColor = p.color;
          ctx.shadowBlur = p.shape === 'confetti' ? 4 : 10;

          if (p.shape === 'spark') {
            ctx.fillRect(-p.size * 1.4, -p.size * 0.35, p.size * 2.8, p.size * 0.7);
          } else if (p.shape === 'shard') {
            ctx.beginPath();
            ctx.moveTo(0, -p.size);
            ctx.lineTo(p.size * 0.8, p.size * 0.6);
            ctx.lineTo(-p.size * 0.7, p.size * 0.8);
            ctx.closePath();
            ctx.fill();
          } else if (p.shape === 'confetti') {
            ctx.fillRect(-p.size, -p.size * 0.45, p.size * 2, p.size * 0.9);
          } else {
            ctx.beginPath();
            ctx.arc(0, 0, p.size, 0, Math.PI * 2);
            ctx.fill();
          }
          ctx.restore();
        }
        ctx.restore();

        if (
          particlesRef.current.length > 0 ||
          wavesRef.current.length > 0 ||
          beamsRef.current.length > 0 ||
          flashRef.current.alpha > 0.015
        ) {
          rafRef.current = requestAnimationFrame(tick);
        } else {
          ctx.clearRect(0, 0, curRect.width, curRect.height);
          rafRef.current = null;
        }
      };
      rafRef.current = requestAnimationFrame(tick);
    };

    startLoop();
  }, [burst]);

  useEffect(() => {
    return () => {
      if (rafRef.current !== null) {
        cancelAnimationFrame(rafRef.current);
      }
    };
  }, []);

  return (
    <>
      <canvas
        ref={canvasRef}
        aria-hidden="true"
        className="pointer-events-none absolute inset-0 z-30 h-full w-full"
      />
      {crisisDangerActive && (
        <div
          aria-hidden="true"
          className="pointer-events-none absolute inset-0 z-20 rounded-2xl animate-crisis-vignette"
          style={{
            boxShadow: 'inset 0 0 65px 8px rgba(244, 63, 94, 0.55)',
          }}
        />
      )}
    </>
  );
}
