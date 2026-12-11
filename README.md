# Containerized Data Collection System

## Author
Eriks Masals

## Project objective

The objective of this project is to create a
containerized data collection system using Docker
Compose, MQTT, Python and MySQL.

The remote classroom virtual machine generates
random numbers between 1 and 100 every 10 seconds.

## Technologies used

- Oracle VirtualBox
- Ubuntu Server 26.04 LTS
- Docker
- Docker Compose
- Eclipse Mosquitto MQTT
- Python
- MySQL
- SSH
- GitHub

## Virtual machine configuration

- RAM: 4 GB
- CPU: 2 cores
- Storage: 80 GB
- Network: Bridged Adapter

## System architecture

Classroom VM -> MQTT Broker -> Python Collector -> MySQL

The classroom virtual machine publishes random
numbers to the MQTT broker hosted on my own VM.

The Python collector receives the messages and
stores them in the MySQL database.

## MQTT configuration

- Port: 1883
- Personal topic: EriksMasals/random
- Username and password authentication
- Publishing interval: 10 seconds
- Quality of Service: 1

A unique MQTT topic is used to separate my
messages from other students' messages.

## Implementation process

1. Created a virtual machine using VirtualBox.
2. Installed Ubuntu Server.
3. Configured bridged network communication.
4. Tested communication between the machines.
5. Installed Docker and Docker Compose.
6. Configured the Mosquitto MQTT broker.
7. Created the MySQL database table.
8. Developed the Python collector.
9. Configured Docker Compose.
10. Connected to the classroom VM using SSH.
11. Created a random number publisher.
12. Configured a personal MQTT topic.
13. Verified the collected data in MySQL.

## Running the system

Create the local .env file and Mosquitto password
file before starting the containers.

Start the containers:

    sudo docker compose up -d --build

Check the containers:

    sudo docker compose ps

Check received messages:

    sudo docker compose logs collector

Run the publisher on the classroom VM:

    ./publisher.sh BROKER_IP

Replace BROKER_IP with the actual broker address.

## Testing and results

Network communication was successfully tested
with 0% packet loss.

All three Docker containers started successfully.

The MySQL database successfully stored random
numbers, source names and UTC timestamps.

Example results from testing:

| Source | Random number | Time UTC |
|---|---|---|
| EriksMasals | 62 | 08:22:39 |
| EriksMasals | 41 | 08:22:49 |
| EriksMasals | 43 | 08:22:59 |
| EriksMasals | 2 | 08:23:09 |
| EriksMasals | 67 | 08:23:19 |
| EriksMasals | 23 | 08:23:29 |

## Security

Password files and environment variables are
excluded from the public GitHub repository.

MQTT authentication is enabled. Communication
uses unencrypted MQTT on the classroom network.

## Conclusion

The project successfully demonstrates communication
between two virtual machines using MQTT and a
containerized data collection infrastructure.

Random numbers are automatically generated,
transmitted, received and stored in MySQL.
