import os
import paho.mqtt.client as mqtt
import mysql.connector

def on_connect(client, userdata, flags, reason_code, properties):
    if reason_code == 0:
        print("Connected to MQTT")
        client.subscribe("EriksMasals/random", qos=1)

def on_message(client, userdata, msg):
    try:
        number = int(msg.payload.decode())

        db = mysql.connector.connect(
            host="mysql",
            user="collector",
            password=os.environ["DB_PASSWORD"],
            database="measurements_db"
        )

        cursor = db.cursor()

        cursor.execute(
            "INSERT INTO measurements "
            "(source, random_number, recorded_at) "
            "VALUES (%s, %s, UTC_TIMESTAMP())",
            ("EriksMasals", number)
        )

        db.commit()
        cursor.close()
        db.close()

        print(f"Saved number: {number}")

    except Exception as error:
        print(f"Error: {error}")

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)

client.username_pw_set(
    "classroom",
    os.environ["MQTT_PASSWORD"]
)

client.on_connect = on_connect
client.on_message = on_message

client.connect_async("mosquitto", 1883, 60)
client.loop_forever(retry_first_connection=True)
