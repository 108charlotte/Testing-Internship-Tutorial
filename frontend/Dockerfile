# loads the image
FROM node:22-alpine

# sets the container's working directory
WORKDIR /app

# copies over dependencies before installing, so that the container only re-builds when dependencies are changed
COPY package.json package-lock.json ./
RUN npm install

# copies all application code to the container
COPY . .

# default port from npm run dev - note that this line doesn't actually do anything, its just documentation for humans to know the port
EXPOSE 5173

# the Vite command for running a dev server (npm run dev), plus a host argument (more about this below)
CMD ["npm", "run", "dev", "--", "--host", "0.0.0.0"]