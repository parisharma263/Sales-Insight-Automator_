# Use Node 18 base image
FROM node:20-alpine

# Set working directory
WORKDIR /app

# Copy package files and install dependencies
COPY package*.json ./
RUN npm install

# Copy the rest of the application code
COPY . .

# Expose Vite's default port
EXPOSE 5173

# Start the development server
# Note: --host 0.0.0.0 ensures Vite is accessible from outside the container
CMD ["npm", "run", "dev", "--", "--host", "0.0.0.0"]
