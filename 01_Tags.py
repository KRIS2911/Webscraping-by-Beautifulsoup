import requests
from bs4 import BeautifulSoup

with open ("Sample.html","r") as f:
    html_doc=f.read()

soup = BeautifulSoup(html_doc, 'html.parser')


# print(soup.prettify())
# print(soup.title.string)

# print(soup.p.text)
# print(soup.a)

# print(soup.find("div"))
# print(soup.find(id="last"))
# print(soup.p['class'])

# print(soup.find_all("a"))
# print(soup.find_all("div"))
# print(soup.find_all("div")[2])


# for link in soup.find_all("a"):
#     # print(link.get("href"))
#     print(link.get_text("a"))
# print(soup.get_text())

# print(soup.select("div.bold"))
# print(soup.select("span#italic"))

# print(soup.div.get("class"))
# print(soup.find(class_="bold"))

# print(soup.find_all(class_="under"))

# for child in soup.find(class_="container").children:
#     print(child)

# for parent in soup.find(class_="box").parents:
#     print(parent)

# # We can change content in Html
# cont=soup.find(class_="container")
# cont.name="span"
# cont["class"]="myclass box1"
# cont.string="I am boxes."
# print(cont)

## Make a New Tag
# ultag=soup.new_tag("ul")

# litag=soup.new_tag("li")
# litag.string="Home"
# ultag.append(litag)

# litag=soup.new_tag("li")
# litag.string="About"
# ultag.append(litag)

# soup.html.body.insert(0,ultag)

# with open("modified.html","w") as f:
#     f.write(str(soup))

# cont= soup.find(class_="container")
# print(cont.has_attr("class"))
# print(cont.has_attr("contenteditable"))

# # we can use Functions
# def has_class_but_not_id(tag):
#     return not tag.has_attr("class") and tag.has_attr("id")

# result=soup.find_all(has_class_but_not_id)
# print(result)
    