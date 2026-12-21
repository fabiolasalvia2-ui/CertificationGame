import React from 'react';

const EXAM_CLUE_PATTERNS = [
  'NÃO',
  'MELHOR',
  'MAIS',
  'sem a necessidade de treinar',
  'sem treinar',
  'sem necessidade de configuração',
  'falta de transparência',
  'imagens fotorrealistas',
  'apresentações em vídeo',
  'tempo real',
  'avaliações positivas',
  'negativas',
  'revisado manualmente',
  'sem exemplos fornecidos',
  'aleatoriedade',
  'criatividade',
  'barreiras linguísticas',
  'claro, conciso e persuasivo',
  'diferentes estilos e tons',
  'cálculos de matriz',
  'tensor',
  'computação paralela',
  'Selecione duas opções',
];

const CLUE_REGEX = new RegExp(`(${EXAM_CLUE_PATTERNS.join('|')})`, 'gi');

export function HighlightedPrompt({ text }: { text: string }): React.ReactElement {
  const parts = text.split(CLUE_REGEX);

  return (
    <>
      {parts.map((part, index) => {
        const isMatch = EXAM_CLUE_PATTERNS.some(
          (pattern) => pattern.toLowerCase() === part.toLowerCase()
        );
        if (isMatch) {
          const isNegation = part.toUpperCase() === 'NÃO';
          return (
            <span
              key={index}
              className={
                isNegation
                  ? 'underline decoration-rose-400 decoration-2 underline-offset-4 font-extrabold text-rose-300'
                  : 'underline decoration-amber-400/80 decoration-2 underline-offset-4 font-bold text-amber-200'
              }
            >
              {part}
            </span>
          );
        }
        return <React.Fragment key={index}>{part}</React.Fragment>;
      })}
    </>
  );
}
