import json
from idlelib.iomenu import encoding

from Tools.scripts.objgraph import printundef
from pyexpat import features

with open("product.json",'r', encoding="utf-8") as f:
    data = json.load(f)

output = []
a = data.get("product",{}).get("productDetails",{})
name = a.get("name")
brand_name = a.get("brandName")

links = []
for j in a.get("images"):
    if j.get("format")=="product":
        links.append(j.get("url"))

color = []
for m in a.get("baseOptions"):
    for n in m.get("options",{}):
        price_data = n.get("priceData")
        price = price_data.get("value")
        discount = price_data.get("discountPercent")
        d_price = price_data.get("discountValue")
        color.append(n.get("color"))

#product.sizeData.sizechart[0].brickBrandSizes[0].sizeName
sizes = []
for i in data.get("product").get("sizeData").get("sizechart"):
    for j in i.get("brickBrandSizes"):
        sizes.append(j.get("sizeName"))

disount_codes = []
for i in a.get("potentialPromotions"):
    d = {}
    d["code"] = i.get("code")
    d["description"] = i.get("description")
    d["maxSavingPrice"] = i.get("maxSavingPrice")
    disount_codes.append(d)


product_details_key=["Size Tip","Mood","Bottomwear Fabric","Length","Package Contains","Set Type","Wash Care","Fabric Detail"]
product_details_value=[]
for i in a.get("featureData",{}):
    product_details_value.append(i.get("featureValues",{})[0].get("value",{}))

product_details={}
for i in range(len(product_details_key)):
    product_details[product_details_key[i]]=product_details_value[i]

for i in a.get("baseOptions"):
    return_policy = i.get("selected").get("returnContent")

our_promise = a.get("our_promise")

result = {
    "Product_name":name,
    "brand_name":brand_name,
    "images": links,
    "price":price,
    "discount_percentage" : discount,
    "disount_price" : d_price,
    "color" : color,
    "sizes" : sizes,
    "disount_codes" : disount_codes,
    "product_details" : product_details,
    "return_policy" : return_policy,
    "our_promise" : our_promise
}
print(result)

output.append(result)
with open("all_output.json","w",encoding = "utf-8") as f1:
    json.dump(result,f1,indent=4,ensure_ascii=False)