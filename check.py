import csv
_search="python"
with open ("hacker_news.csv","r") as file:
    reder=csv.DictReader(file)

    # python_data=[row for  row in reder if 'python' in row['title'].lower()]
    
    # amazon_data=[row for row in reder if '.amazon' in row['url'].lower()]
    
    # file.seek(0)
    # reder=csv.DictReader(file)

    # print("data related to python")
    # c=0
    # for row in python_data:
    #     print(row)
    #     c+=1
    # print(f"{c} is occorance of python :- ")


    # print("url colom values :- ")
    # for row in reder:
    #     print(row['url'])

    # #re-filter the data for amazon
    # reder=csv.DictReader(file)
    # amazon_data=[row for row in reder if 'amazon' in str(row['url'].lower())]

    # print(amazon_data)
    # d=0
    # print("data from amazon")
    # for row in amazon_data:
    #     print(row)
    #     d+=1
    # print(f"{d} is amazon acourance ")

    # for i in reder:
    #     if 'amazon' in i['url']:
    #         print(i["url"])

    amazon_data=[i for i in reder if 'amazon' in i['url'].lower()]
    file.seek(0)

    python_data=[row for  row in reder if 'python' in row['title'].lower()]
    c=0
    for i in amazon_data:
        print(i)
        c+=1
    print(c)

    d=0
    for i in python_data:
        print(i)
        d+=1
    print(f"{d} accoracy of Python")
    print(f"{c} accoracy of amazon")

    file.seek(0)
    
    data_both=[ i for i in reder if 'python' in i['title'].lower() and 'amazon' in i['url'].lower()]
    e=0
    for i in data_both:
        print(i)
        e+=1
    print(f"{d}  Python")
    print(f"{c}  amazon")
    print(f"{e}  both")
    