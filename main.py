import random
import time

# Event Broker
class EventBroker:

    def publish(self, event_name, data):
        print(f"\n[EVENT PUBLISHED] {event_name}")
        print(f"Data: {data}")

        self.consume(event_name, data)

    def consume(self, event_name, data):

        if event_name == "EnergyGenerated":
            marketplace_service(data)

        elif event_name == "TradeCreated":
            payment_service(data)

        elif event_name == "PaymentFailed":
            cancel_trade(data)


# IoT Service
def iot_service(broker):

    energy = random.randint(1, 10)

    data = {
        "seller": "UserA",
        "energy": energy
    }

    broker.publish("EnergyGenerated", data)


# Marketplace Service
def marketplace_service(data):

    print("\n[Marketplace Service]")
    print("Matching buyer and seller...")

    trade = {
        "seller": data["seller"],
        "buyer": "UserB",
        "energy": data["energy"],
        "price": data["energy"] * 5
    }

    broker.publish("TradeCreated", trade)


# Payment Service
def payment_service(trade):

    print("\n[Payment Service]")
    print("Processing payment...")

    success = random.choice([True, False])

    if success:
        print("Payment Successful")
        print(trade)

    else:
        print("Payment Failed")

        broker.publish("PaymentFailed", trade)


# Compensation Transaction
def cancel_trade(trade):

    print("\n[Marketplace Service]")
    print("Cancelling trade because payment failed")
    print(trade)


# Main Program
broker = EventBroker()

for i in range(3):

    print("\n========================")
    print(f"Simulation {i + 1}")
    print("========================")

    iot_service(broker)

    time.sleep(1)