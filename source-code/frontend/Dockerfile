# FaceDetectAPI console image (Next.js standalone server). Three stages: install, build, run as a user without administrator rights.
# The address of the admin API is read when the image is BUILT (it is written into the rewrite rule): pass --build-arg ADMIN_API_ORIGIN=http://admin-api:8000.
FROM node:22-alpine AS deps
WORKDIR /app
COPY package.json package-lock.json ./
RUN npm ci --ignore-scripts

FROM node:22-alpine AS build
WORKDIR /app
ARG ADMIN_API_ORIGIN=http://admin-api:8000
ENV ADMIN_API_ORIGIN=${ADMIN_API_ORIGIN} NEXT_TELEMETRY_DISABLED=1
COPY --from=deps /app/node_modules ./node_modules
COPY . .
RUN npm run build

FROM node:22-alpine
WORKDIR /app
ENV NODE_ENV=production NEXT_TELEMETRY_DISABLED=1 PORT=3000 HOSTNAME=0.0.0.0
RUN addgroup -S -g 10001 fdapi && adduser -S -u 10001 -G fdapi fdapi
COPY --from=build --chown=fdapi:fdapi /app/.next/standalone ./
COPY --from=build --chown=fdapi:fdapi /app/.next/static ./.next/static
COPY --from=build --chown=fdapi:fdapi /app/public ./public
USER fdapi
EXPOSE 3000
HEALTHCHECK --interval=15s --timeout=3s --start-period=15s --retries=5 CMD ["node", "-e", "fetch('http://127.0.0.1:3000/login').then(r=>process.exit(r.status<500?0:1)).catch(()=>process.exit(1))"]
CMD ["node", "server.js"]
