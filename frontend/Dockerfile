FROM node:18-alpine
WORKDIR /app
# On copie tout ce qu'il y a dans votre dossier frontend (dont votre nouvel index.html)
COPY . .
RUN npm install -g serve
# On sert directement le dossier courant
CMD ["serve", "-s", ".", "-l", "3000"]