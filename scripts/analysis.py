import pandas as pd
import matplotlib.pyplot as plt

# ----------------------------
# CARGAR DATASETS
# ----------------------------

orders = pd.read_csv("data/olist_orders_dataset.csv")
customers = pd.read_csv("data/olist_customers_dataset.csv")
products = pd.read_csv("data/olist_products_dataset.csv")
order_items = pd.read_csv("data/olist_order_items_dataset.csv")
payments = pd.read_csv("data/olist_payments_dataset.csv")

print(orders.head())
print(customers.head())

orders.info()
print(orders.shape)

# ----------------------------
# ANALISIS DE ESTADO PEDIDOS
# ----------------------------

print(orders["order_status"].value_counts())

# usar solo pedidos entregados
orders = orders[orders["order_status"] == "delivered"]

# ----------------------------
# CONVERTIR FECHAS
# ----------------------------

orders["order_purchase_timestamp"] = pd.to_datetime(orders["order_purchase_timestamp"])
orders["order_delivered_customer_date"] = pd.to_datetime(orders["order_delivered_customer_date"])

# ----------------------------
# CREAR COLUMNA MES
# ----------------------------

orders["month"] = orders["order_purchase_timestamp"].dt.to_period("M")

# ----------------------------
# PEDIDOS POR MES
# ----------------------------

orders_per_month = orders.groupby("month")["order_id"].nunique()

plt.figure(figsize=(10,5))
orders_per_month.plot()
plt.title("Pedidos por mes")
plt.xlabel("Mes")
plt.ylabel("Cantidad de pedidos")
plt.grid(True)

plt.savefig("outputs/orders_per_month.png")

plt.show()

# ----------------------------
# JOIN PEDIDOS + CLIENTES
# ----------------------------

orders_customers = orders.merge(customers, on="customer_id")

orders_by_state = orders_customers["customer_state"].value_counts()

print(orders_by_state)

# ----------------------------
# TOP 10 CIUDADES CON MAS PEDIDOS
# ----------------------------

top_cities = orders_customers["customer_city"].value_counts().head(10)

print("Top 10 ciudades con más pedidos")
print(top_cities)

plt.figure(figsize=(10,5))

top_cities.plot(kind="bar")

plt.title("Top 10 ciudades con más pedidos")
plt.xlabel("Ciudad")
plt.ylabel("Cantidad de pedidos")

plt.xticks(rotation=45)

plt.savefig("outputs/top_cities_orders.png")

plt.show()


# ----------------------------
# JOIN PEDIDOS + ITEMS
# ----------------------------

orders_items = orders.merge(order_items, on="order_id")

print(orders_items.head())
print(orders_items.shape)

# ----------------------------
# INGRESOS TOTALES
# ----------------------------

total_revenue = orders_items["price"].sum()

print("Revenue total del ecommerce:", total_revenue)

# ----------------------------
# REVENUE POR MES
# ----------------------------

revenue_per_month = orders_items.groupby("month")["price"].sum()

plt.figure(figsize=(10,5))
revenue_per_month.plot()
plt.title("Revenue por mes")
plt.xlabel("Mes")
plt.ylabel("Revenue")
plt.grid(True)

plt.savefig("outputs/revenue_per_month.png")

plt.show()

# ----------------------------
# TICKET PROMEDIO
# ----------------------------

total_orders = orders["order_id"].nunique()

aov = total_revenue / total_orders

print("Total pedidos:", total_orders)
print("Ticket promedio:", aov)

# ----------------------------
# TICKET PROMEDIO POR MES
# ----------------------------

orders_per_month = orders.groupby("month")["order_id"].nunique()
aov_per_month = revenue_per_month / orders_per_month

plt.figure(figsize=(10,5))
aov_per_month.plot()
plt.title("Ticket promedio por mes")
plt.xlabel("Mes")
plt.ylabel("AOV")
plt.grid(True)

plt.savefig("outputs/aov_per_month.png")

plt.show()

# ----------------------------
# TOP PRODUCTOS POR REVENUE
# ----------------------------

top_products_revenue = orders_items.groupby("product_id")["price"].sum().sort_values(ascending=False).head(10)

print("Top 10 productos por revenue")
print(top_products_revenue)

# ----------------------------
# JOIN ITEMS + PRODUCTOS
# ----------------------------

items_products = order_items.merge(products, on="product_id")

# ----------------------------
# REVENUE POR CATEGORIA
# ----------------------------

revenue_by_category = items_products.groupby("product_category_name")["price"].sum().sort_values(ascending=False)

print(revenue_by_category.head(10))

# ----------------------------
# GRAFICO CATEGORIAS
# ----------------------------

plt.figure(figsize=(10,5))
revenue_by_category.head(10).plot(kind="bar")

plt.title("Top 10 categorias por revenue")
plt.xlabel("Categoria")
plt.ylabel("Revenue")

plt.savefig("outputs/top_categories_revenue.png")

plt.show()

# ----------------------------
# TIEMPO PROMEDIO DE ENTREGA
# ----------------------------

orders["delivery_time"] = (orders["order_delivered_customer_date"] - orders["order_purchase_timestamp"]).dt.days

avg_delivery = orders["delivery_time"].mean()

print("Tiempo promedio de entrega (dias):", avg_delivery)