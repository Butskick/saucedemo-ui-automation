#Сортировка от A до Z
def test_sort_products_from_a_to_z(login):

    login.locator(".product_sort_container").select_option("az")

    names = login.locator("[data-test='inventory-item-name']").all_text_contents()

    assert sorted(names) == names

#Сортировка от Z до A
def test_sort_products_from_z_to_a(login):

    login.locator(".product_sort_container").select_option("za")
    
    names = login.locator("[data-test='inventory-item-name']").all_text_contents()

    assert sorted(names, reverse=True) == names

#Сортировка от дешёвого к дорогому
def test_sort_products_from_price_low_to_high(login):

    login.locator(".product_sort_container").select_option("lohi")
    
    prices = login.locator("[data-test='inventory-item-price']").all_text_contents()

    numeric_prices = [
    float(price.replace("$", ""))
    for price in prices
    ]

    assert sorted(numeric_prices) == numeric_prices
   
#Сортировка от дорогого к дешёвому
def test_sort_products_from_price_high_to_low(login):

    login.locator(".product_sort_container").select_option("hilo")
    prices = login.locator("[data-test='inventory-item-price']").all_text_contents()

    numeric_prices = [
    float(price.replace("$", ""))
    for price in prices
    ]

    assert sorted(numeric_prices, reverse=True) == numeric_prices

