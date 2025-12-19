def provision_server(clients_db, server_tiers, client_name, tier, months):
        total_cost = 0
        monthly_cost = 0
        discount_amount = 0
        budget = 0
        if client_name not in clients_db:
                raise KeyError("Client unknown")
        if tier not in server_tiers:
                raise KeyError("Tier does not exist")    
        if type(months) != int:
                raise ValueError("Contract Length invalid")
        if months < 1:
                raise ValueError("Contract length invalid")
        monthly_cost = server_tiers[tier]['cost']
        discount_amount = server_tiers[tier]['discount']
        total_cost = months * monthly_cost
        if months >= 12:
                total_cost = total_cost - discount_amount
                total_cost = float(total_cost)
        
        current_budget = float(clients_db[client_name]['budget'])
        if current_budget < total_cost: 
                raise ValueError("Budget exceeded")
        clients_db[client_name]['budget'] = current_budget - total_cost
        return float(total_cost)

def run_provisioning(clients_db, server_tiers, request_list):
        contract_value = 0.0
        errors_logged = 0
        for request in request_list:
                try:
                        total = provision_server(clients_db, server_tiers, *request)
                        contract_value += total
                except Exception as e: 
                        print("Provisioning Failed:", e)
                        errors_logged += 1
        return {'contract_value': contract_value, 'errors_logged': errors_logged}

        
tiers = {
    "Basic": {"cost": 10.0, "discount": 10.0}, # Discount applies if 12+ months
    "Pro":   {"cost": 50.0, "discount": 50.0}
}

# Format: {ClientName: {"budget": float}}
clients = {
    "StartupCo": {"budget": 200.0},
    "MegaCorp":  {"budget": 1000.0}
}

requests = [
    ("StartupCo", "Basic", 12),  # Valid. Cost: (12*10)-10 = 110. Rem: 90.
    ("StartupCo", "Pro", 5),     # Error: Cost 250 > 90.
    ("MegaCorp", "Ultra", 1),    # Error: Tier does not exist.
    ("GhostLLC", "Basic", 1),    # Error: Client unknown.
    ("MegaCorp", "Pro", 0.5)     # Error: Contract length invalid (type/value).
]


b =  run_provisioning(clients, tiers, requests)
print(b)

        
                

        
