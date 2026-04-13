import os
import json
import logging
from dotenv import load_dotenv
import uuid
import time
from datetime import datetime
from zoneinfo import ZoneInfo
import paho.mqtt.client as mqtt
from paho.mqtt.client import CallbackAPIVersion
from models import session, TestData
from sqlalchemy import desc

load_dotenv()

MQTT_HOST = os.getenv("MQTT_HOST", "localhost")
MQTT_PORT = int(os.getenv("MQTT_PORT", 1883))
MQTT_USER = os.getenv("MQTT_USER", "admin")
MQTT_PASS = os.getenv("MQTT_PASS", "admin")
MQTT_TOPIC = os.getenv("MQTT_TOPIC", "test")

logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)


def on_connect(client, userdata, flags, rc, properties=None):
    if rc == 0:
        logger.info(f"Conectado al broker MQTT en {MQTT_HOST}:{MQTT_PORT}")
        client.subscribe(MQTT_TOPIC)
        logger.info(f"Suscrito al tópico: {MQTT_TOPIC}")
    else:
        logger.error(f"Fallo al conectar al broker MQTT, código de retorno: {rc}")


def on_message(client, userdata, msg):
    try:
        topic = msg.topic
        payload = msg.payload.decode("utf-8", errors="replace")

        logger.info(f"Mensaje recibido en el tópico '{topic}': {payload[:100]}...")

        try:
            data = json.loads(payload)
        except json.JSONDecodeError:
            logger.warning("Payload no es JSON válido, ignorando mensaje.")
            return

        # Verificar que vengan los campos esperados
        if all(k in data for k in ("id", "first_name", "last_name", "timestamp")):
            
            # Obtener el timestamp del mensaje actual y remover la zona horaria
            current_timestamp = datetime.fromisoformat(data["timestamp"])
            # Convertir a naive (sin zona horaria) para consistencia con SQLAlchemy
            if current_timestamp.tzinfo is not None:
                current_timestamp = current_timestamp.replace(tzinfo=None)
            
            # Buscar el último registro para calcular la diferencia
            last_record = session.query(TestData).order_by(desc(TestData.id)).first()
            time_delta = None
            
            if last_record and last_record.timestamp:
                # Calcular diferencia en segundos
                time_delta = (current_timestamp - last_record.timestamp).total_seconds()
                logger.info(f"Diferencia de tiempo con el anterior: {time_delta:.2f} segundos")
            
            # Crear y guardar el nuevo registro
            record = TestData(
                user_id=data["id"],
                first_name=data["first_name"],
                last_name=data["last_name"],
                timestamp=current_timestamp,
                time_delta=time_delta
            )

            session.add(record)
            session.commit()

            logger.info(f"Datos añadidos a la base de datos - ID: {record.user_id}, Delta: {time_delta}")

        else:
            logger.warning("Mensaje recibido sin campos esperados, ignorado.")

    except Exception as e:
        logger.error(f"Error al procesar mensaje: {e}", exc_info=True)


def on_disconnect(client, userdata, flags, rc, properties=None):
    if rc != 0:
        logger.warning(f"Desconexión inesperada del broker MQTT, código de retorno: {rc}")
    else:
        logger.info("Desconectado del broker MQTT")


def main():
    logger.info("Iniciando servicio de suscriptor MQTT...")

    client_id = f"subscriber-{uuid.uuid4()}"
    logger.info(f"Usando ID de cliente: {client_id}")
    client = mqtt.Client(
        client_id=client_id, callback_api_version=CallbackAPIVersion.VERSION2
    )
    client.username_pw_set(MQTT_USER, MQTT_PASS)

    client.reconnect_delay_set(min_delay=1, max_delay=120)

    client.on_connect = on_connect
    client.on_message = on_message
    client.on_disconnect = on_disconnect

    max_retries = 5
    retry_delay = 5

    for attempt in range(max_retries):
        try:
            logger.info(
                f"Intentando conectar al broker MQTT (intento {attempt + 1}/{max_retries})..."
            )
            client.connect(MQTT_HOST, MQTT_PORT, keepalive=120)
            break
        except Exception as e:
            logger.warning(
                f"Intento de conexión MQTT {attempt + 1}/{max_retries} fallido: {e}"
            )
            if attempt < max_retries - 1:
                time.sleep(retry_delay)
            else:
                logger.error(
                    "Fallo al conectar al broker MQTT después del máximo de reintentos"
                )
                return

    try:
        logger.info("Iniciando ciclo del cliente MQTT...")
        client.loop_forever()
    except KeyboardInterrupt:
        logger.info("Señal de apagado recibida")
    finally:
        client.disconnect()
        logger.info("Servicio de suscriptor detenido")


if __name__ == "__main__":
    main()