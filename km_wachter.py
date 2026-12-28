
def calculate_wear(distance, service_limit):
    if service_limit <= 0:
        raise ValueError("Service limit must be positive")

    wear_percent = (distance / service_limit) * 100
    return wear_percent


def check_maintenance(distance, service_limit):
    wear = calculate_wear(distance, service_limit)

    if wear >= 80:
        return "WARNING: Maintenance required"

    return "Vehicle condition normal"


if __name__ == "__main__":
    distance = 14900
    service_limit = 15000

    wear = calculate_wear(distance, service_limit)

    print(f"Wear percentage: {wear:.2f}%")
    print(check_maintenance(distance, service_limit))
