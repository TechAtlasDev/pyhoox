import asyncio
import pyhoox
from pyhoox import HookPriority, ExecutionStrategy

# Complex real-world scenario: E-commerce order processing

class Order:
    def __init__(self, order_id, user_id, items, total):
        self.order_id = order_id
        self.user_id = user_id  
        self.items = items
        self.total = total
        self.status = "pending"

@pyhoox.hook("order_validation", priority=HookPriority.CRITICAL)
def validate_order(order):
    print(f"[VALIDATION] Validating order {order.order_id}")
    if order.total <= 0:
        raise ValueError("Invalid order total")
    print(f"[VALIDATION] ✓ Order {order.order_id} is valid")

@pyhoox.hook("order_processing", priority=HookPriority.HIGH)
def inventory_check(order):
    print(f"[INVENTORY] Checking stock for order {order.order_id}")
    # Simulate inventory check
    print(f"[INVENTORY] ✓ Stock available for {len(order.items)} items")

@pyhoox.hook("order_processing")
async def payment_processing(order):
    print(f"[PAYMENT] Processing payment for order {order.order_id}")
    await asyncio.sleep(0.2)  # Simulate payment API call
    print(f"[PAYMENT] ✓ Payment of ${order.total} processed")

@pyhoox.hook("order_processing")
def shipping_calculation(order):  
    print(f"[SHIPPING] Calculating shipping for order {order.order_id}")
    shipping_cost = len(order.items) * 5.99
    print(f"[SHIPPING] ✓ Shipping cost: ${shipping_cost}")
    return shipping_cost

@pyhoox.hook("order_processing", priority=HookPriority.LOW)
def analytics_tracking(order):
    print(f"[ANALYTICS] Tracking order {order.order_id} - User: {order.user_id}")

@pyhoox.hook("order_completion")
async def send_confirmation_email(order):
    print(f"[EMAIL] Sending confirmation for order {order.order_id}")
    await asyncio.sleep(0.1)  # Simulate email sending
    print(f"[EMAIL] ✓ Confirmation sent to user {order.user_id}")

@pyhoox.hook("order_completion")
def update_loyalty_points(order):
    points = int(order.total * 0.1)  # 10% back as points
    print(f"[LOYALTY] Adding {points} points to user {order.user_id}")

@pyhoox.conditional_hook(lambda order: order.total > 100)
def vip_processing(order):
    print(f"[VIP] 🌟 High-value order {order.order_id} gets VIP treatment!")

@pyhoox.once_hook("system_startup")
def initialize_payment_gateway():
    print("[STARTUP] 🏦 Payment gateway initialized")

@pyhoox.hookable(
    before_hooks=["order_validation"], 
    after_hooks=["order_completion"]
)
async def process_order(order):
    print(f"\n📦 PROCESSING ORDER {order.order_id}")
    
    # Main processing with different strategies
    print("⚡ Running critical checks...")
    pyhoox.trigger("order_validation", order)
    
    print("🔄 Running parallel processing...")  
    await pyhoox.async_trigger("order_processing", order, 
                              _strategy=ExecutionStrategy.PARALLEL)
    
    order.status = "completed"
    print(f"✅ Order {order.order_id} processed successfully!")
    return order

async def main():
    print("=== Test 10: Complete Real-World Demo ===")
    print("🛍️  E-COMMERCE ORDER PROCESSING SYSTEM")
    
    # System startup
    pyhoox.trigger("system_startup")
    
    # Create sample orders
    orders = [
        Order("ORD-001", "user123", ["laptop", "mouse"], 89.99),
        Order("ORD-002", "user456", ["phone", "case", "charger"], 299.99),
        Order("ORD-003", "vip789", ["headphones"], 150.00)
    ]
    
    # Use namespaces for different subsystems
    with pyhoox.namespace("ecommerce"):
        # Add subsystem-specific hooks
        pyhoox.use("fraud_detection", 
                  lambda order: print(f"[FRAUD] ✓ Order {order.order_id} passed fraud check"))
        
        with pyhoox.namespace("warehouse"):
            pyhoox.use("pick_items", 
                      lambda order: print(f"[WAREHOUSE] 📦 Picking {len(order.items)} items"))
            pyhoox.use("pack_order",
                      lambda order: print(f"[WAREHOUSE] 📬 Order {order.order_id} packed"))
    
    # Process all orders
    for order in orders:
        print(f"\n{'='*50}")
        
        # Fraud detection in ecommerce namespace
        with pyhoox.namespace("ecommerce"):
            pyhoox.trigger("fraud_detection", order)
            
            # Warehouse operations
            with pyhoox.namespace("warehouse"):
                pyhoox.trigger("pick_items", order)
                pyhoox.trigger("pack_order", order)
        
        # Main order processing
        processed_order = await process_order(order)
        
        # Conditional VIP processing
        pyhoox.trigger("vip_processing", order)
    
    # System statistics
    print(f"\n{'='*50}")
    print("📊 SYSTEM STATISTICS")
    pyhoox.print_stats()
    
    # Show execution performance
    instance = pyhoox.get_global_instance()
    history = instance.get_execution_history(limit=10)
    
    print(f"\n⚡ Recent Performance (last 10 executions):")
    for exec_info in history[-5:]:
        status_emoji = "✅" if exec_info.status.value == "success" else "❌"
        print(f"  {status_emoji} {exec_info.hook_name}: {exec_info.execution_time:.4f}s")
    
    print(f"\n🎯 Total hooks in system: {instance.get_hook_count()}")
    print(f"🔥 Orders processed: {len(orders)}")
    print("\n🎉 DEMO COMPLETED SUCCESSFULLY!")

if __name__ == "__main__":
    asyncio.run(main())
