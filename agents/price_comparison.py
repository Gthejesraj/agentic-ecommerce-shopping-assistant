class PriceComparisonAgent:
    def __init__(self):
        pass

    def compare_prices(self, products):
       
        if not products or isinstance(products, dict) and "error" in products:
            return {"error": "No products to compare"}

        # Filter out products without price
        valid_products = []
        for p in products:
            if p.get("price"):
                # Simple parsing of price string like "$100.00" -> 100.00
                try:
                    price_str = p["price"].replace("$", "").replace(",", "").split(" ")[0]
                    p["price_value"] = float(price_str)
                    valid_products.append(p)
                except:
                    continue
        
        # Sort by price
        sorted_products = sorted(valid_products, key=lambda x: x["price_value"])
        
        return {
            "lowest_price": sorted_products[0] if sorted_products else None,
            "all_sorted": sorted_products
        }
