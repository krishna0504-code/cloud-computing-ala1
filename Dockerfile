FROM nginx:alpine
ARG INSTANCE=Instance
COPY site/index.html /usr/share/nginx/html/index.html
RUN sed -i "s/__NAME__/${INSTANCE}/g" /usr/share/nginx/html/index.html && mkdir -p /data
EXPOSE 80
