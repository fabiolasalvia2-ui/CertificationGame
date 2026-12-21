FROM node:22-slim

WORKDIR /app

# Install dependencies first for layer caching
COPY package.json package-lock.json* ./
RUN npm install --legacy-peer-deps --no-audit --no-fund

# Copy project source, versioned exam packs, audio, art, and standalone Empires build
COPY . .

# Build the React app bundle (optional fallback to /empires if skipped)
RUN npm run build

ENV NODE_ENV=production
ENV PORT=3000
EXPOSE 3000

CMD ["npx", "tsx", "server.ts"]
