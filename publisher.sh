#!/bin/bash

BROKER="${1:?Provide broker IP address}"
TOPIC="EriksMasals/random"

read -rsp "Enter MQTT password: " MQTT_PASSWORD
echo

while true
do
    NUMBER=$(shuf -i 1-100 -n 1)

    if mosquitto_pub \
        -h "$BROKER" \
        -p 1883 \
        -u classroom \
        -P "$MQTT_PASSWORD" \
        -t "$TOPIC" \
        -q 1 \
        -m "$NUMBER"
    then
        echo "Published random number: $NUMBER"
    else
        echo "Publishing failed"
    fi

    sleep 10
done
