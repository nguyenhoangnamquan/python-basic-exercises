import string
def return_index_searching(List1, keyword):
    """Cho List1 trước gồm n articles, gõ keyword để tìm ra nằm trong article nào
    rồi return index của article đó
    """
    List1moi=[] #lập dsach mới 1, 1 article = 1 dict VD [[article 1], [article 2]], tách các chữ trong 1 article ra thành riêng biệt. VD [['a', 'b', 'c', 'd'], ['e', 'f', 'g', 'h']]
    List2moi=[] #lập dsach mới 2, trả về các giá trị True False khi được tìm
    List3moi=[] #lập dsach mới 3, trả về toàn bộ index của các giá trị True
    for ele in List1: #duyệt qua hết các phần tử, sau đó viết thường
        non_mark=ele.translate(str.maketrans("", "", string.punctuation)) #xóa hết các dấu rác trong 1 article
        lower_ele=non_mark.lower()
        Ptu_tach=lower_ele.split() #tách từng phần tử thành từng chữ riêng biệt rồi đắp vào dsach 1
        List1moi.append(Ptu_tach)
    for list_phu in List1moi: #dò qua hết các dict trong dsach 1, keyword đúng trả True, tạo thành dsach 2
        List2moi.append(keyword in list_phu)
    for ptu in range (len(List2moi)): #trả index của các gtri True, lập thành dsach 3
        if List2moi[ptu]==True:
            List3moi.append(ptu)
    return List3moi

Given_list=["C dit <>?{dai.", "Tao di .,ngu", "D di choi"] #gồm 3 articles
Given_keyword="ngu"

def multi_word_search(doc_list, keywords):
    """
    Takes list of documents (each document is a string) and a list of keywords.  
    Returns a dictionary where each key is a keyword, and the value is a list of indices
    (from doc_list) of the documents containing that keyword

    >>> doc_list = ["The Learn Python Challenge Casino.", "They bought a car and a casino", "Casinoville"]
    >>> keywords = ['casino', 'they']
    >>> multi_word_search(doc_list, keywords)
    {'casino': [0, 1], 'they': [1]}
    """
    diction=dict()
    for keyword in keywords:
        chi_so=return_index_searching(doc_list, keyword)
        diction.update({keyword:chi_so}) #giống append trong list
    return diction

doc_list=['The Learn Python Challenge Casino', 'They bought a car', 'Casinoville?']
keywords=['casino']
print(multi_word_search(doc_list, keywords))
