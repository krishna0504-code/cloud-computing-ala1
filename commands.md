# Assignment 2 – commands (run inside the assignment2 folder)
docker --version
docker run hello-world
docker compose up -d --build
docker ps
docker stats --no-stream
docker inspect vm1 --format "CPU={{.HostConfig.NanoCpus}} MEM={{.HostConfig.Memory}}"
docker inspect vm2 --format "CPU={{.HostConfig.NanoCpus}} MEM={{.HostConfig.Memory}}"
docker inspect vm3 --format "CPU={{.HostConfig.NanoCpus}} MEM={{.HostConfig.Memory}}"
# isolation tests
docker exec vm1 hostname
docker exec vm2 hostname
docker exec vm1 ping -c 2 vm2
docker exec vm1 ping -c 2 vm3
docker exec vm1 sh -c "echo hello-from-vm1 > /data/file.txt"
docker exec vm1 cat /data/file.txt
docker exec vm2 ls /data
# stop and clean
docker compose down
