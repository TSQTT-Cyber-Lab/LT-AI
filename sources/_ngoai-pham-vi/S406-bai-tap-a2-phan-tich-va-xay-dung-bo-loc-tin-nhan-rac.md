<!-- source: S406 | 90-LUU-TRU/HK1-2025-2026/Bai-nop-sinh-vien/A2/Nguyễn Trí Thượng_74802_assignsubmission_file/Bài tập A2/Bài tập A2 - Phân tích và xây dựng bộ lọc tin nhắn rác .ipynb -->
# [S406] Bài tập A2 - Phân tích và xây dựng bộ lọc tin nhắn rác .ipynb

# PHÃN TÃCH VÃ XÃY Dá»°NG Bá» Lá»C TIN NHáº®N RÃC

## Má»¥c tiÃªu bÃ i táº­p
- PhÃ¢n tÃ­ch dá»¯ liá»u tin nháº¯n spam/ham tá»« file CSV
- XÃ¢y dá»±ng bá» lá»c tin nháº¯n rÃ¡c sá»­ dá»¥ng phÆ°Æ¡ng phÃ¡p Äáº¿m tá»« khÃ³a
- ÄÃ¡nh giÃ¡ hiá»u suáº¥t cá»§a bá» lá»c qua cÃ¡c chá» sá» Accuracy, Precision, Recall
- Visualize káº¿t quáº£ phÃ¢n tÃ­ch vÃ  hiá»u suáº¥t

## PhÆ°Æ¡ng phÃ¡p tiáº¿p cáº­n
1. **Tiá»n xá»­ lÃ½ dá»¯ liá»u**: LÃ m sáº¡ch vÃ  chuáº©n hÃ³a vÄn báº£n
2. **PhÃ¢n tÃ­ch tá»« khÃ³a**: TÃ¬m cÃ¡c tá»« xuáº¥t hiá»n nhiá»u trong spam
3. **XÃ¢y dá»±ng bá» lá»c**: Sá»­ dá»¥ng ngÆ°á»¡ng sá» tá»« khÃ³a Äá» phÃ¢n loáº¡i
4. **ÄÃ¡nh giÃ¡ vÃ  tá»i Æ°u**: Test vá»i cÃ¡c ngÆ°á»¡ng khÃ¡c nhau

```python
# Import cÃ¡c thÆ° viá»n cáº§n thiáº¿t
import pandas as pd # thÆ° viá»n xá»­ lÃ½ dá»¯ liá»u
import re # thÆ° viá»n xá»­ lÃ½ chuá»i vÄn báº£n
import string # thÆ° viá»n xá»­ lÃ½ chuá»i kÃ½ tá»±
from collections import Counter # thÆ° viá»n Äáº¿m táº§n sá»
import matplotlib.pyplot as plt # thÆ° viá»n váº½ biá»u Äá»
```

## 1. IMPORT THÆ¯ VIá»N VÃ KHá»I Táº O

Trong pháº§n nÃ y, chÃºng ta import cÃ¡c thÆ° viá»n cáº§n thiáº¿t cho viá»c:
- **pandas**: Xá»­ lÃ½ dá»¯ liá»u dáº¡ng báº£ng tá»« file CSV
- **re**: Xá»­ lÃ½ biá»u thá»©c chÃ­nh quy Äá» lÃ m sáº¡ch vÄn báº£n
- **string**: Xá»­ lÃ½ chuá»i kÃ½ tá»±
- **Counter**: Äáº¿m táº§n suáº¥t xuáº¥t hiá»n cá»§a cÃ¡c tá»«
- **matplotlib**: Váº½ biá»u Äá» trá»±c quan hÃ³a káº¿t quáº£

```python
# Äá»c file CSV vá»i encoding phÃ¹ há»£p
data = pd.read_csv('C:\\Users\\nguye\\OneDrive\\MÃ¡y tÃ­nh\\Láº­p trÃ¬nh AI & KHDL\\BÃ i táº­p A2\\spam.csv', encoding='latin-1')

# Chá» giá»¯ láº¡i 2 cá»t cáº§n thiáº¿t
data = data[['v1', 'v2']]
data.columns = ['label', 'message']

# Kiá»m tra dá»¯ liá»u
print("Sá» lÆ°á»£ng tin nháº¯n:", len(data))
print("PhÃ¢n bá» nhÃ£n:")
print(data['label'].value_counts())
```

## 2. Äá»C VÃ KHÃM PHÃ Dá»® LIá»U

### MÃ´ táº£ dataset
- **File CSV**: spam.csv chá»©a dá»¯ liá»u vá» tin nháº¯n spam vÃ  ham (khÃ´ng spam)
- **Encoding latin-1**: Sá»­ dá»¥ng Äá» Äá»c cÃ¡c kÃ½ tá»± Äáº·c biá»t trong dataset
- **Cáº¥u trÃºc dá»¯ liá»u**:
  - Cá»t v1: NhÃ£n (spam/ham)
  - Cá»t v2: Ná»i dung tin nháº¯n

### Má»¥c tiÃªu phÃ¢n tÃ­ch
1. Kiá»m tra sá» lÆ°á»£ng tin nháº¯n trong dataset
2. PhÃ¢n tÃ­ch phÃ¢n bá» giá»¯a spam vÃ  ham
3. Äáº£m báº£o dá»¯ liá»u ÄÆ°á»£c Äá»c chÃ­nh xÃ¡c

```python
# Chuyá»n Äá»i DataFrame thÃ nh list of dictionaries
messages = [] # list Äá» lÆ°u trá»¯ tin nháº¯n
for index, row in data.iterrows(): # duyá»t qua tá»«ng hÃ ng trong DataFrame
    messages.append({ # táº¡o dictionary cho má»i tin nháº¯n
        'label': row['label'], # nhÃ£n cá»§a tin nháº¯n
        'message': row['message']}) # ná»i dung tin nháº¯n

print(f"ÄÃ£ chuyá»n Äá»i {len(messages)} tin nháº¯n") # in sá» lÆ°á»£ng tin nháº¯n ÄÃ£ chuyá»n Äá»i
```

## 3. CHUYá»N Äá»I Äá»NH Dáº NG Dá»® LIá»U

### LÃ½ do chuyá»n Äá»i
- **DataFrame â List of Dictionaries**: GiÃºp dá» dÃ ng thao tÃ¡c tá»«ng tin nháº¯n
- **Cáº¥u trÃºc rÃµ rÃ ng**: Má»i tin nháº¯n lÃ  má»t dictionary vá»i 2 key: 'label' vÃ  'message'
- **Hiá»u quáº£ xá»­ lÃ½**: Thuáº­n tiá»n cho viá»c láº·p qua dá»¯ liá»u vÃ  phÃ¢n tÃ­ch

### Káº¿t quáº£ mong Äá»£i
Chuyá»n Äá»i thÃ nh cÃ´ng toÃ n bá» dataset thÃ nh format phÃ¹ há»£p cho cÃ¡c bÆ°á»c xá»­ lÃ½ tiáº¿p theo.

```python

def clean_text(text): # HÃ m lÃ m sáº¡ch vÄn báº£n
    """
    LÃ m sáº¡ch vÄn báº£n: chuyá»n vá» chá»¯ thÆ°á»ng, xÃ³a dáº¥u cÃ¢u
    1. Chuyá»n vá» chá»¯ thÆ°á»ng
    2. XÃ³a cÃ¡c kÃ½ tá»± Äáº·c biá»t, chá» giá»¯ chá»¯ vÃ  sá»
    3. Chuáº©n hÃ³a khoáº£ng tráº¯ng
    """
    # Chuyá»n vá» chá»¯ thÆ°á»ng
    text = text.lower()

    # XÃ³a cÃ¡c kÃ½ tá»± khÃ´ng pháº£i chá»¯ cÃ¡i vÃ  sá»
    text = re.sub(r'[^a-zA-Z0-9\s]', '', text)

    # XÃ³a khoáº£ng tráº¯ng thá»«a
    text = ' '.join(text.split())

    # Tráº£ vá» vÄn báº£n ÄÃ£ lÃ m sáº¡ch
    return text

# Test hÃ m
test_message = "FREE! Win $1000 NOW!!! Call 123-456-7890"
print("Original:", test_message)
print("Cleaned:", clean_text(test_message))
```

## 4. TIá»N Xá»¬ LÃ VÄN Báº¢N - HÃM CLEAN_TEXT

### Má»¥c ÄÃ­ch
LÃ m sáº¡ch vÄn báº£n Äá» chuáº©n hÃ³a dá»¯ liá»u trÆ°á»c khi phÃ¢n tÃ­ch:

### CÃ¡c bÆ°á»c xá»­ lÃ½
1. **Chuyá»n vá» chá»¯ thÆ°á»ng**: Äáº£m báº£o tÃ­nh nháº¥t quÃ¡n (FREE = free)
2. **XÃ³a kÃ½ tá»± Äáº·c biá»t**: Chá» giá»¯ láº¡i chá»¯ cÃ¡i, sá» vÃ  khoáº£ng tráº¯ng
3. **Chuáº©n hÃ³a khoáº£ng tráº¯ng**: Loáº¡i bá» khoáº£ng tráº¯ng thá»«a

### Lá»£i Ã­ch
- **TÄng Äá» chÃ­nh xÃ¡c**: CÃ¡c tá»« giá»ng nhau ÄÆ°á»£c xá»­ lÃ½ thá»ng nháº¥t
- **Giáº£m nhiá»u**: Loáº¡i bá» cÃ¡c kÃ½ tá»± khÃ´ng cáº§n thiáº¿t
- **Tá»i Æ°u hiá»u suáº¥t**: Giáº£m kÃ­ch thÆ°á»c vÃ  Äá» phá»©c táº¡p cá»§a dá»¯ liá»u

```python
# HÃ m tÃ¡ch tá»«
def tokenize(text): # chá»©c nÄng chÃ­nh cá»§a hÃ m nÃ y lÃ  tÃ¡ch vÄn báº£n thÃ nh cÃ¡c tá»« riÃªng láº»
    """
    TÃ¡ch vÄn báº£n thÃ nh danh sÃ¡ch cÃ¡c tá»«
    1. LÃ m sáº¡ch vÄn báº£n trÆ°á»c báº±ng clean_text()
    2. TÃ¡ch thÃ nh list cÃ¡c tá»«
    """
    return clean_text(text).split()

# Test hÃ m
words = tokenize("FREE! Win $1000 NOW!!!")
print("Tokens:", words)
```

## 5. TOKENIZATION - TÃCH Tá»ª

### KhÃ¡i niá»m Tokenization
**Tokenization** lÃ  quÃ¡ trÃ¬nh tÃ¡ch vÄn báº£n thÃ nh cÃ¡c ÄÆ¡n vá» nhá» hÆ¡n (tokens), thÆ°á»ng lÃ  cÃ¡c tá»« riÃªng láº».

### Quy trÃ¬nh
1. Gá»i hÃ m `clean_text()` Äá» lÃ m sáº¡ch vÄn báº£n trÆ°á»c
2. Sá»­ dá»¥ng `split()` Äá» tÃ¡ch thÃ nh list cÃ¡c tá»«

### Ã nghÄ©a trong bÃ i toÃ¡n
- **Chuáº©n bá» cho phÃ¢n tÃ­ch**: Chuyá»n vÄn báº£n thÃ nh format cÃ³ thá» xá»­ lÃ½ ÄÆ°á»£c
- **Äáº¿m tá»« khÃ³a**: Má»i token sáº½ ÄÆ°á»£c kiá»m tra xem cÃ³ pháº£i tá»« khÃ³a spam khÃ´ng
- **CÆ¡ sá» cho machine learning**: Tokens lÃ  ÄÆ¡n vá» cÆ¡ báº£n cho cÃ¡c thuáº­t toÃ¡n NLP

```python
# PhÃ¢n tÃ­ch tá»« xuáº¥t hiá»n nhiá»u trong spam
def analyze_spam_words(messages):
    """
    PhÃ¢n tÃ­ch tá»« xuáº¥t hiá»n nhiá»u trong spam
    1. TÃ¡ch riÃªng tá»« trong tin nháº¯n spam vÃ  khÃ´ng spam
    2. Äáº¿m táº§n suáº¥t xuáº¥t hiá»n cá»§a tá»«ng tá»«
    3. TÃ¬m cÃ¡c tá»« xuáº¥t hiá»n nhiá»u trong spam vÃ  Ã­t trong ham
    """
    spam_words = [] # danh sÃ¡ch tá»« trong tin nháº¯n spam
    ham_words = [] # danh sÃ¡ch tá»« trong tin nháº¯n khÃ´ng pháº£i spam

    # TÃ¡ch tá»« vÃ  phÃ¢n loáº¡i
    for msg in messages:
        words = tokenize(msg['message']) # tÃ¡ch tá»« trong tin nháº¯n
        if msg['label'] == 'spam': # náº¿u lÃ  spam
            spam_words.extend(words) # thÃªm tá»« vÃ o danh sÃ¡ch spam
        else: # náº¿u khÃ´ng pháº£i spam
            ham_words.extend(words) # thÃªm tá»« vÃ o danh sÃ¡ch ham

    # Äáº¿m táº§n suáº¥t
    spam_counter = Counter(spam_words) # Äáº¿m tá»« trong spam
    ham_counter = Counter(ham_words) # Äáº¿m tá»« trong ham

    # TÃ¬m tá»« xuáº¥t hiá»n nhiá»u trong spam nhÆ°ng Ã­t trong ham
    spam_keywords = [] # danh sÃ¡ch tá»« khÃ³a spam
    for word, spam_count in spam_counter.most_common(100): # láº¥y 100 tá»« phá» biáº¿n nháº¥t trong spam
        if len(word) > 2:  # Bá» qua tá»« quÃ¡ ngáº¯n
            ham_count = ham_counter.get(word, 0) # sá» láº§n xuáº¥t hiá»n trong ham
            spam_ratio = spam_count / (ham_count + 1)  # +1 Äá» trÃ¡nh chia cho 0

            if spam_ratio > 2 and spam_count > 5:  # Xuáº¥t hiá»n Ã­t nháº¥t 5 láº§n
                spam_keywords.append(word) # thÃªm tá»« vÃ o danh sÃ¡ch tá»« khÃ³a spam

    return spam_keywords[:30]  # Láº¥y top 30 tá»«

# PhÃ¢n tÃ­ch dá»¯ liá»u
spam_keywords = analyze_spam_words(messages) # phÃ¢n tÃ­ch tá»« khÃ³a spam
print("Tá»« khÃ³a spam ÄÆ°á»£c phÃ¡t hiá»n:", spam_keywords) # in tá»« khÃ³a spam
```

## 6. PHÃN TÃCH Tá»ª KHÃA SPAM Tá»° Äá»NG

### Thuáº­t toÃ¡n phÃ¡t hiá»n tá»« khÃ³a spam
Sá»­ dá»¥ng **phÆ°Æ¡ng phÃ¡p thá»ng kÃª** Äá» tá»± Äá»ng tÃ¬m ra cÃ¡c tá»« Äáº·c trÆ°ng cá»§a spam:

### CÃ¡c bÆ°á»c thá»±c hiá»n
1. **PhÃ¢n tÃ¡ch dá»¯ liá»u**: TÃ¡ch riÃªng tá»« trong tin nháº¯n spam vÃ  ham
2. **Äáº¿m táº§n suáº¥t**: Sá»­ dá»¥ng Counter Äá» Äáº¿m sá» láº§n xuáº¥t hiá»n cá»§a má»i tá»«
3. **TÃ­nh tá»· lá»**: `spam_ratio = spam_count / (ham_count + 1)`
4. **Lá»c tá»« khÃ³a**: Chá» chá»n tá»« cÃ³ tá»· lá» > 2 vÃ  xuáº¥t hiá»n Ã­t nháº¥t 5 láº§n

### Æ¯u Äiá»m cá»§a phÆ°Æ¡ng phÃ¡p
- **Tá»± Äá»ng hÃ³a**: KhÃ´ng cáº§n Äá»nh nghÄ©a tá»« khÃ³a thá»§ cÃ´ng
- **Dá»±a trÃªn dá»¯ liá»u**: Pháº£n Ã¡nh ÄÃºng Äáº·c Äiá»m cá»§a dataset cá»¥ thá»
- **CÃ³ thá» Äiá»u chá»nh**: Thay Äá»i cÃ¡c ngÆ°á»¡ng Äá» tá»i Æ°u káº¿t quáº£

```python
# Danh sÃ¡ch tá»« khÃ³a spam dá»±a trÃªn kinh nghiá»m
manual_spam_keywords = [
    'free', 'win', 'winner', 'cash', 'prize', 'money', 'call', 'click',
    'urgent', 'limited', 'offer', 'deal', 'discount', 'sale', 'buy',
    'now', 'today', 'congratulations', 'selected', 'claim', 'guaranteed',
    'bonus', 'reward', 'gift', 'promotion', 'exclusive', 'special']

# Káº¿t há»£p hai danh sÃ¡ch
all_spam_keywords = list(set(spam_keywords + manual_spam_keywords)) # loáº¡i bá» tá»« trÃ¹ng láº·p báº±ng set vÃ  chuyá»n vá» list
print(f"Tá»ng sá» tá»« khÃ³a spam: {len(all_spam_keywords)}") # in tá»ng sá» tá»« khÃ³a spam
```

## 7. Káº¾T Há»¢P Tá»ª KHÃA THá»¦ CÃNG VÃ Tá»° Äá»NG

### PhÆ°Æ¡ng phÃ¡p Hybrid (káº¿t há»£p)
Sá»­ dá»¥ng cáº£ hai cÃ¡ch tiáº¿p cáº­n Äá» tÄng Äá» chÃ­nh xÃ¡c:

### Tá»« khÃ³a thá»§ cÃ´ng (Manual Keywords)
- **Dá»±a trÃªn kinh nghiá»m**: CÃ¡c tá»« thÆ°á»ng xuáº¥t hiá»n trong spam thá»±c táº¿
- **Tá»« khÃ³a phá» biáº¿n**: free, win, money, urgent, limited, offer...
- **Bao quÃ¡t rá»ng**: KhÃ´ng bá» giá»i háº¡n bá»i dataset cá»¥ thá»

### Tá»« khÃ³a tá»± Äá»ng (Automatic Keywords)
- **Dá»±a trÃªn dá»¯ liá»u**: PhÃ¢n tÃ­ch thá»ng kÃª tá»« dataset hiá»n táº¡i
- **PhÃ¹ há»£p ngá»¯ cáº£nh**: Pháº£n Ã¡nh ÄÃºng Äáº·c Äiá»m cá»§a dá»¯ liá»u

### Lá»£i Ã­ch káº¿t há»£p
- **Äá» bao phá»§ cao**: KhÃ´ng bá» sÃ³t tá»« khÃ³a quan trá»ng
- **TÄng Äá» chÃ­nh xÃ¡c**: Káº¿t há»£p Æ°u Äiá»m cá»§a cáº£ hai phÆ°Æ¡ng phÃ¡p
- **Loáº¡i bá» trÃ¹ng láº·p**: Sá»­ dá»¥ng `set()` Äá» Äáº£m báº£o tá»« khÃ³a duy nháº¥t

```python
# HÃ m Äáº¿m sá» tá»« khÃ³a spam trong tin nháº¯n
def count_spam_keywords(message, spam_keywords):
    """
    Äáº¿m sá» lÆ°á»£ng tá»« khÃ³a spam trong tin nháº¯n
    1. TÃ¡ch tin nháº¯n thÃ nh cÃ¡c tá»«
    2. Äáº¿m sá» tá»« náº±m trong danh sÃ¡ch tá»« khÃ³a spam
    """
    words = tokenize(message) # tÃ¡ch tá»« trong tin nháº¯n
    spam_count = 0 # biáº¿n Äáº¿m sá» tá»« khÃ³a spam

    for word in words: # duyá»t qua tá»«ng tá»«
        if word in spam_keywords: # náº¿u tá»« cÃ³ trong danh sÃ¡ch tá»« khÃ³a spam
            spam_count += 1 # tÄng biáº¿n Äáº¿m

    return spam_count # tráº£ vá» sá» tá»« khÃ³a spam trong tin nháº¯n
```

## 8. XÃY Dá»°NG HÃM Äáº¾M Tá»ª KHÃA SPAM

### Chá»©c nÄng chÃ­nh
HÃ m `count_spam_keywords()` Äáº¿m sá» lÆ°á»£ng tá»« khÃ³a spam xuáº¥t hiá»n trong má»t tin nháº¯n cá»¥ thá».

### Thuáº­t toÃ¡n
1. **Tokenize tin nháº¯n**: TÃ¡ch tin nháº¯n thÃ nh cÃ¡c tá»« riÃªng láº»
2. **Duyá»t tá»«ng tá»«**: Kiá»m tra tá»«ng tá»« cÃ³ trong danh sÃ¡ch tá»« khÃ³a spam khÃ´ng
3. **Äáº¿m vÃ  tráº£ vá»**: TÃ­ch lÅ©y sá» lÆ°á»£ng tá»« khÃ³a spam tÃ¬m ÄÆ°á»£c

### á»¨ng dá»¥ng
- **CÆ¡ sá» cho phÃ¢n loáº¡i**: Sá» tá»« khÃ³a spam lÃ  chá» sá» quan trá»ng Äá» quyáº¿t Äá»nh
- **ÄÃ¡nh giÃ¡ má»©c Äá» spam**: CÃ ng nhiá»u tá»« khÃ³a spam thÃ¬ cÃ ng kháº£ nÄng lÃ  spam
- **TÃ­nh toÃ¡n confidence**: CÃ³ thá» dÃ¹ng lÃ m Äá» tin cáº­y cho dá»± ÄoÃ¡n

```python
# HÃ m phÃ¢n loáº¡i tin nháº¯n
def classify_spam(message, spam_keywords, threshold=2): # ngÆ°á»¡ng sá» tá»« khÃ³a spam Äá» xÃ¡c Äá»nh lÃ  spam
    """
    PhÃ¢n loáº¡i tin nháº¯n lÃ  spam hoáº·c ham
    1. Äáº¿m sá» tá»« khÃ³a spam trong tin nháº¯n
    2. So sÃ¡nh vá»i ngÆ°á»¡ng threshold
    3. Tráº£ vá» nhÃ£n vÃ  sá» lÆ°á»£ng tá»« khÃ³a spam
    message (str): Tin nháº¯n cáº§n phÃ¢n loáº¡i
    spam_keywords (list): Danh sÃ¡ch tá»« khÃ³a spam
    threshold (int): NgÆ°á»¡ng sá» tá»« khÃ³a Äá» xÃ¡c Äá»nh spam (máº·c Äá»nh = 2)

    """
    # Gá»i hÃ m spam_count Äá» Äáº¿m sá» tá»« khÃ³a spam trong tin nháº¯n
    spam_count = count_spam_keywords(message, spam_keywords) # Äáº¿m sá» tá»« khÃ³a spam trong tin nháº¯n

    if spam_count >= threshold: # náº¿u sá» tá»« khÃ³a spam lá»n hÆ¡n hoáº·c báº±ng ngÆ°á»¡ng
        return 'spam', spam_count # tráº£ vá» nhÃ£n spam vÃ  sá» tá»« khÃ³a spam
    else: # náº¿u sá» tá»« khÃ³a spam nhá» hÆ¡n ngÆ°á»¡ng
        return 'ham', spam_count # tráº£ vá» nhÃ£n ham vÃ  sá» tá»« khÃ³a spam

# Test vá»i má»t vÃ i vÃ­ dá»¥
test_messages = [
    "Congratulations! You've won a FREE iPhone! Call now to claim your prize!",
    "Hi, how are you doing today?",
    "URGENT: Limited time offer! Buy now and get 50% discount!",
    "Can we meet for lunch tomorrow?"
]

print("Káº¿t quáº£ phÃ¢n loáº¡i:")
for msg in test_messages:
    result, count = classify_spam(msg, all_spam_keywords)
    print(f"'{msg[:50]}...' -> {result} (spam words: {count})")
```

## 9. HÃM PHÃN LOáº I CHÃNH - CLASSIFY_SPAM

### NguyÃªn lÃ½ hoáº¡t Äá»ng
Sá»­ dá»¥ng **ngÆ°á»¡ng threshold** Äá» phÃ¢n loáº¡i tin nháº¯n dá»±a trÃªn sá» lÆ°á»£ng tá»« khÃ³a spam.

### Logic phÃ¢n loáº¡i
```
if spam_count >= threshold:
    return 'spam'
else:
    return 'ham'
```

### Tham sá» quan trá»ng
- **threshold (ngÆ°á»¡ng)**: Sá» tá»« khÃ³a spam tá»i thiá»u Äá» xÃ¡c Äá»nh lÃ  spam
  - Threshold tháº¥p â Nháº¡y cáº£m hÆ¡n (Ã­t false negative, nhiá»u false positive)
  - Threshold cao â NghiÃªm ngáº·t hÆ¡n (Ã­t false positive, nhiá»u false negative)

### Káº¿t quáº£ tráº£ vá»
- **Tuple (label, count)**: Vá»«a cÃ³ nhÃ£n phÃ¢n loáº¡i, vá»«a cÃ³ sá» tá»« khÃ³a Äá» phÃ¢n tÃ­ch
- **Transparency**: NgÆ°á»i dÃ¹ng cÃ³ thá» hiá»u lÃ½ do táº¡i sao tin nháº¯n ÄÆ°á»£c phÃ¢n loáº¡i nhÆ° váº­y

```python
# ÄÃ¡nh giÃ¡ hiá»u suáº¥t cá»§a bá» lá»c
def evaluate_filter(messages, spam_keywords, threshold=2): # ngÆ°á»¡ng sá» tá»« khÃ³a spam Äá» xÃ¡c Äá»nh lÃ  spam
    """
    ÄÃ¡nh giÃ¡ hiá»u suáº¥t cá»§a bá» lá»c
    """
    correct = 0 # biáº¿n Äáº¿m sá» dá»± ÄoÃ¡n ÄÃºng
    total = len(messages) # tá»ng sá» tin nháº¯n

    confusion_matrix = {'TP': 0, 'TN': 0, 'FP': 0, 'FN': 0} # ma tráº­n nháº§m láº«n
    #ma tráº­n nháº§m láº«n gá»m:
    # TP: True Positive - Dá»± ÄoÃ¡n ÄÃºng lÃ  spam
    # TN: True Negative - Dá»± ÄoÃ¡n ÄÃºng lÃ  ham
    # FP: False Positive - Dá»± ÄoÃ¡n sai lÃ  spam (thá»±c táº¿ lÃ  ham)
    # FN: False Negative - Dá»± ÄoÃ¡n sai lÃ  ham (thá»±c táº¿ lÃ  spam)

    # Duyá»t qua táº¥t cáº£ tin nháº¯n Äá» ÄÃ¡nh giÃ¡
    for msg in messages: # duyá»t qua tá»«ng tin nháº¯n
        actual = msg['label'] # nhÃ£n thá»±c táº¿
        predicted, _ = classify_spam(msg['message'], spam_keywords, threshold) # nhÃ£n dá»± ÄoÃ¡n
        # Náº¿u dá»± ÄoÃ¡n ÄÃºng thÃ¬ tÄng biáº¿n correct lÃªn 1, ngÆ°á»£c láº¡i khÃ´ng thay Äá»i

        # Cáº­p nháº­t sá» dá»± ÄoÃ¡n ÄÃºng
        if actual == predicted: # náº¿u nhÃ£n thá»±c táº¿ báº±ng nhÃ£n dá»± ÄoÃ¡n
            correct += 1 # tÄng biáº¿n Äáº¿m sá» dá»± ÄoÃ¡n ÄÃºng

        # Cáº­p nháº­t confusion matrix
        if actual == 'spam' and predicted == 'spam': # náº¿u thá»±c táº¿ lÃ  spam vÃ  dá»± ÄoÃ¡n lÃ  spam
            confusion_matrix['TP'] += 1 # tÄng biáº¿n TP
        elif actual == 'ham' and predicted == 'ham': # náº¿u thá»±c táº¿ lÃ  ham vÃ  dá»± ÄoÃ¡n lÃ  ham
            confusion_matrix['TN'] += 1 # tÄng biáº¿n TN
        elif actual == 'ham' and predicted == 'spam': # náº¿u thá»±c táº¿ lÃ  ham nhÆ°ng dá»± ÄoÃ¡n lÃ  spam
            confusion_matrix['FP'] += 1 # tÄng biáº¿n FP
        else: # ngÆ°á»£c láº¡i, náº¿u thá»±c táº¿ lÃ  spam nhÆ°ng dá»± ÄoÃ¡n lÃ  ham
            confusion_matrix['FN'] += 1 # tÄng biáº¿n FN
    # TÃ­nh cÃ¡c chá» sá»
    accuracy = correct / total # Äá» chÃ­nh xÃ¡c
    precision = confusion_matrix['TP'] / (confusion_matrix['TP'] + confusion_matrix['FP']) # Äá» chÃ­nh xÃ¡c
    recall = confusion_matrix['TP'] / (confusion_matrix['TP'] + confusion_matrix['FN']) # Äá» nháº¡y

    return { # tráº£ vá» cÃ¡c chá» sá» ÄÃ¡nh giÃ¡
        'accuracy': accuracy,
        'precision': precision,
        'recall': recall,
        'confusion_matrix': confusion_matrix
    }

# ÄÃ¡nh giÃ¡ vá»i cÃ¡c ngÆ°á»¡ng khÃ¡c nhau
thresholds = [1, 2, 3, 4, 5] # cÃ¡c ngÆ°á»¡ng Äá» thá»­ nghiá»m
results = [] # danh sÃ¡ch lÆ°u káº¿t quáº£ ÄÃ¡nh giÃ¡

# Thá»­ vá»i cÃ¡c ngÆ°á»¡ng khÃ¡c nhau vÃ  in káº¿t quáº£
for threshold in thresholds: # duyá»t qua tá»«ng ngÆ°á»¡ng
    result = evaluate_filter(messages, all_spam_keywords, threshold) # ÄÃ¡nh giÃ¡ bá» lá»c vá»i ngÆ°á»¡ng hiá»n táº¡i
    results.append({
        'threshold': threshold,
        'accuracy': result['accuracy'],
        'precision': result['precision'],
        'recall': result['recall']
    })

    print(f"NgÆ°á»¡ng {threshold}: Accuracy={result['accuracy']:.3f}, "
          f"Precision={result['precision']:.3f}, Recall={result['recall']:.3f}")
```

## 10. ÄÃNH GIÃ HIá»U SUáº¤T Bá» Lá»C

### CÃ¡c chá» sá» ÄÃ¡nh giÃ¡ quan trá»ng

#### 1. Confusion Matrix (Ma tráº­n nháº§m láº«n)
| Thá»±c táº¿ \ Dá»± ÄoÃ¡n | Spam | Ham |
|-------------------|------|-----|
| **Spam**          | TP   | FN  |
| **Ham**           | FP   | TN  |

- **TP (True Positive)**: Dá»± ÄoÃ¡n ÄÃºng lÃ  spam
- **TN (True Negative)**: Dá»± ÄoÃ¡n ÄÃºng lÃ  ham
- **FP (False Positive)**: Dá»± ÄoÃ¡n sai lÃ  spam (tin nháº¯n bÃ¬nh thÆ°á»ng bá» cháº·n nháº§m)
- **FN (False Negative)**: Dá»± ÄoÃ¡n sai lÃ  ham (spam khÃ´ng ÄÆ°á»£c phÃ¡t hiá»n)

#### 2. CÃ¡c chá» sá» hiá»u suáº¥t
- **Accuracy** = (TP + TN) / Total â Tá»· lá» dá»± ÄoÃ¡n ÄÃºng tá»ng thá»
- **Precision** = TP / (TP + FP) â Trong sá» dá»± ÄoÃ¡n spam, bao nhiÃªu % thá»±c sá»± lÃ  spam
- **Recall** = TP / (TP + FN) â Trong tá»ng sá» spam, bao nhiÃªu % ÄÆ°á»£c phÃ¡t hiá»n

### Má»¥c tiÃªu tá»i Æ°u hÃ³a
- **Cao Precision**: TrÃ¡nh cháº·n nháº§m tin nháº¯n quan trá»ng
- **Cao Recall**: PhÃ¡t hiá»n ÄÆ°á»£c nhiá»u spam nháº¥t cÃ³ thá»
- **CÃ¢n báº±ng**: TÃ¬m ngÆ°á»¡ng phÃ¹ há»£p cho cáº£ hai chá» sá»

```python
# Váº½ biá»u Äá» hiá»u suáº¥t Äá» chá»©ng minh áº£nh hÆ°á»ng cá»§a ngÆ°á»¡ng vá»i hiá»u suáº¥t
import matplotlib.pyplot as plt

# Chuáº©n bá» dá»¯ liá»u cho biá»u Äá»
thresholds = [r['threshold'] for r in results] # cÃ¡c ngÆ°á»¡ng
accuracies = [r['accuracy'] for r in results] # Äá» chÃ­nh xÃ¡c
precisions = [r['precision'] for r in results] # Äá» chÃ­nh xÃ¡c
recalls = [r['recall'] for r in results] # Äá» nháº¡y

# Váº½ biá»u Äá»
plt.figure(figsize=(10, 6))
plt.plot(thresholds, accuracies, 'o-', label='Accuracy')
plt.plot(thresholds, precisions, 's-', label='Precision')
plt.plot(thresholds, recalls, '^-', label='Recall')
plt.xlabel('NgÆ°á»¡ng sá» tá»« khÃ³a spam')
plt.ylabel('Äiá»m sá»')
plt.title('Hiá»u suáº¥t bá» lá»c spam theo ngÆ°á»¡ng')
plt.legend()
plt.grid(True)
plt.show()
```

## 11. TRá»°C QUAN HÃA HIá»U SUáº¤T THEO NGÆ¯á» NG

### Má»¥c ÄÃ­ch biá»u Äá»
PhÃ¢n tÃ­ch áº£nh hÆ°á»ng cá»§a **ngÆ°á»¡ng threshold** Äáº¿n hiá»u suáº¥t cá»§a bá» lá»c spam.

### CÃ¡c ÄÆ°á»ng biá»u diá»n
- **Accuracy (â)**: Äá» chÃ­nh xÃ¡c tá»ng thá»
- **Precision (â¡)**: Tá»· lá» dá»± ÄoÃ¡n spam chÃ­nh xÃ¡c
- **Recall (â³)**: Tá»· lá» phÃ¡t hiá»n ÄÆ°á»£c spam

### PhÃ¢n tÃ­ch xu hÆ°á»ng
- **NgÆ°á»¡ng tháº¥p** (threshold = 1):
  - Recall cao (phÃ¡t hiá»n nhiá»u spam)
  - Precision tháº¥p (nhiá»u false positive)

- **NgÆ°á»¡ng cao** (threshold â¥ 4):
  - Precision cao (Ã­t false positive)
  - Recall tháº¥p (bá» sÃ³t spam)

### TÃ¬m Äiá»m tá»i Æ°u
NgÆ°á»¡ng tá»t nháº¥t lÃ  Äiá»m cÃ¢n báº±ng giá»¯a Precision vÃ  Recall, thÆ°á»ng á» **threshold = 2 hoáº·c 3**.

```python
# Váº½ biá»u Äá» top 15 tá»« khÃ³a spam
top_spam_words = analyze_spam_words(messages)[:15] # láº¥y top 15 tá»« khÃ³a spam
word_counts = [] # danh sÃ¡ch lÆ°u sá» láº§n xuáº¥t hiá»n cá»§a tá»« khÃ³a

for word in top_spam_words: # duyá»t qua tá»«ng tá»« khÃ³a spam
    count = sum(1 for msg in messages # Äáº¿m sá» tin nháº¯n spam chá»©a tá»« khÃ³a
                if msg['label'] == 'spam' and word in tokenize(msg['message'])) # náº¿u tin nháº¯n lÃ  spam vÃ  chá»©a tá»« khÃ³a
    word_counts.append(count) # thÃªm sá» láº§n xuáº¥t hiá»n vÃ o danh sÃ¡ch

plt.figure(figsize=(12, 6))
plt.barh(range(len(top_spam_words)), word_counts)
plt.yticks(range(len(top_spam_words)), top_spam_words)
plt.xlabel('Sá» láº§n xuáº¥t hiá»n')
plt.title('Top 15 tá»« khÃ³a spam phá» biáº¿n')
plt.tight_layout()
plt.show()
```

## 12. PHÃN TÃCH Tá»ª KHÃA SPAM PHá» BIáº¾N

### Má»¥c ÄÃ­ch phÃ¢n tÃ­ch
Trá»±c quan hÃ³a **top 15 tá»« khÃ³a spam** ÄÆ°á»£c sá»­ dá»¥ng nhiá»u nháº¥t trong dataset.

### ThÃ´ng tin biá»u Äá»
- **Trá»¥c Y**: Danh sÃ¡ch cÃ¡c tá»« khÃ³a spam ÄÆ°á»£c sáº¯p xáº¿p theo táº§n suáº¥t
- **Trá»¥c X**: Sá» láº§n xuáº¥t hiá»n trong tin nháº¯n spam
- **Äá»nh dáº¡ng**: Biá»u Äá» cá»t ngang (horizontal bar chart) Äá» dá» Äá»c tÃªn tá»« khÃ³a

### Ã nghÄ©a thá»±c tiáº¿
1. **Hiá»u Äáº·c Äiá»m spam**: Nhá»¯ng tá»« nÃ o xuáº¥t hiá»n nhiá»u nháº¥t
2. **Cáº£i thiá»n bá» lá»c**: Æ¯u tiÃªn cÃ¡c tá»« khÃ³a cÃ³ táº§n suáº¥t cao
3. **PhÃ¡t hiá»n xu hÆ°á»ng**: Spam thÆ°á»ng sá»­ dá»¥ng tá»« khÃ³a marketing, khuyáº¿n mÃ£i

### á»¨ng dá»¥ng
- **Cáº­p nháº­t tá»« khÃ³a**: ThÃªm cÃ¡c tá»« má»i phÃ¡t hiá»n vÃ o danh sÃ¡ch
- **Äiá»u chá»nh trá»ng sá»**: CÃ³ thá» gÃ¡n trá»ng sá» cao hÆ¡n cho tá»« xuáº¥t hiá»n nhiá»u
- **GiÃ¡o dá»¥c ngÆ°á»i dÃ¹ng**: Nháº­n biáº¿t cÃ¡c dáº¥u hiá»u spam phá» biáº¿n

```python

# hÃ m nÃ y Äá» phÃ¢n loáº¡i tin nháº¯n má»i vÃ  tráº£ vá» nhÃ£n cÃ¹ng Äá» tin cáº­y
# má»¥c dÃ­ch sá»­ dá»¥ng trong thá»±c táº¿ lÃ  Äá» phÃ¡t hiá»n vÃ  lá»c spam
# VÃ­ dá»¥: trong email, tin nháº¯n SMS, bÃ¬nh luáº­n trÃªn máº¡ng xÃ£ há»i, v.v.
class SpamFilter:
    """
    Class triá»n khai bá» lá»c spam hoÃ n chá»nh:
    - Khá»i táº¡o vá»i danh sÃ¡ch tá»« khÃ³a vÃ  ngÆ°á»¡ng
    - CÃ³ cÃ¡c phÆ°Æ¡ng thá»©c xá»­ lÃ½ text vÃ  dá»± ÄoÃ¡n
    - Há» trá»£ dá»± ÄoÃ¡n ÄÆ¡n láº» vÃ  hÃ ng loáº¡t
    """
    def __init__(self, spam_keywords, threshold=2):
        self.spam_keywords = spam_keywords
        self.threshold = threshold

    def clean_text(self, text): #lÃ m sáº¡ch vÄn báº£n
        text = text.lower()
        text = re.sub(r'[^a-zA-Z0-9\s]', '', text)
        return ' '.join(text.split())

    def tokenize(self, text): # chá»©c nÄng chÃ­nh cá»§a hÃ m nÃ y lÃ  tÃ¡ch vÄn báº£n thÃ nh cÃ¡c tá»« riÃªng láº»
        return self.clean_text(text).split()

    def predict(self, message): # dá»± ÄoÃ¡n tin nháº¯n lÃ  spam hay ham
        words = self.tokenize(message)
        spam_count = sum(1 for word in words if word in self.spam_keywords)

        if spam_count >= self.threshold:
            return {'label': 'spam', 'confidence': spam_count}
        else:
            return {'label': 'ham', 'confidence': spam_count}

    def predict_batch(self, messages): # dá»± ÄoÃ¡n hÃ ng loáº¡t tin nháº¯n
        return [self.predict(msg) for msg in messages]

# Sá»­ dá»¥ng
spam_filter = SpamFilter(all_spam_keywords, threshold=2)

# Test vá»i tin nháº¯n má»i
new_messages = [
    "Congratulations! You've won $1000! Click here to claim now!",
    "Hey, are we still meeting for coffee later?",
    "URGENT: Your account will be closed! Call immediately!"
]

for msg in new_messages: # duyá»t qua tá»«ng tin nháº¯n má»i
    result = spam_filter.predict(msg) # dá»± ÄoÃ¡n nhÃ£n vÃ  Äá» tin cáº­y
    print(f"'{msg}' -> {result['label']} (confidence: {result['confidence']})")
```

## 14. Káº¾T LUáº¬N VÃ ÄÃNH GIÃ

### Tá»ng káº¿t káº¿t quáº£ Äáº¡t ÄÆ°á»£c

#### 1. XÃ¢y dá»±ng thÃ nh cÃ´ng bá» lá»c spam
-  PhÃ¢n tÃ­ch vÃ  xá»­ lÃ½ dá»¯ liá»u tin nháº¯n spam/ham
-  Tá»± Äá»ng phÃ¡t hiá»n tá»« khÃ³a spam tá»« dá»¯ liá»u
-  Káº¿t há»£p tá»« khÃ³a thá»§ cÃ´ng vÃ  tá»± Äá»ng
-  XÃ¢y dá»±ng hÃ m phÃ¢n loáº¡i vá»i ngÆ°á»¡ng Äiá»u chá»nh ÄÆ°á»£c

#### 2. ÄÃ¡nh giÃ¡ hiá»u suáº¥t chi tiáº¿t
-  Sá»­ dá»¥ng cÃ¡c chá» sá» chuáº©n: Accuracy, Precision, Recall
-  PhÃ¢n tÃ­ch áº£nh hÆ°á»ng cá»§a ngÆ°á»¡ng Äáº¿n hiá»u suáº¥t
-  Trá»±c quan hÃ³a káº¿t quáº£ báº±ng biá»u Äá»

#### 3. Táº¡o sáº£n pháº©m cuá»i cÃ¹ng
-  Class SpamFilter hoÃ n chá»nh, cÃ³ thá» tÃ¡i sá»­ dá»¥ng
-  Há» trá»£ dá»± ÄoÃ¡n ÄÆ¡n láº» vÃ  hÃ ng loáº¡t
-  Code cÃ³ comment chi tiáº¿t, dá» hiá»u vÃ  báº£o trÃ¬

### HÆ°á»ng phÃ¡t triá»n tiáº¿p theo
1. **Machine Learning**: TÃ­ch há»£p Naive Bayes, SVM hoáº·c Neural Networks
2. **Feature Engineering**: ThÃªm cÃ¡c Äáº·c trÆ°ng nhÆ° Äá» dÃ i tin nháº¯n, tá»· lá» chá»¯ hoa
3. **Real-time Processing**: XÃ¢y dá»±ng API Äá» xá»­ lÃ½ real-time
4. **Multilingual**: Má» rá»ng há» trá»£ nhiá»u ngÃ´n ngá»¯

### BÃ i há»c rÃºt ra
- **Tiá»n xá»­ lÃ½ quan trá»ng**: LÃ m sáº¡ch dá»¯ liá»u áº£nh hÆ°á»ng lá»n Äáº¿n káº¿t quáº£
- **CÃ¢n báº±ng Precision-Recall**: Cáº§n tÃ¬m Äiá»m cÃ¢n báº±ng phÃ¹ há»£p vá»i má»¥c tiÃªu
- **Visualization giÃºp Ã­ch**: Biá»u Äá» giÃºp hiá»u rÃµ hÆ¡n vá» dá»¯ liá»u vÃ  káº¿t quáº£

## 13. XÃY Dá»°NG CLASS SPAMFILTER HOÃN CHá»NH

### Thiáº¿t káº¿ hÆ°á»ng Äá»i tÆ°á»£ng (OOP)
Sá»­ dá»¥ng **Class SpamFilter** Äá» ÄÃ³ng gÃ³i táº¥t cáº£ chá»©c nÄng thÃ nh má»t Äá»i tÆ°á»£ng cÃ³ thá» tÃ¡i sá»­ dá»¥ng.

### Cáº¥u trÃºc Class
```python
class SpamFilter:
    def __init__(spam_keywords, threshold)  # Constructor
    def clean_text(text)                    # LÃ m sáº¡ch vÄn báº£n
    def tokenize(text)                      # TÃ¡ch tá»«
    def predict(message)                    # Dá»± ÄoÃ¡n 1 tin nháº¯n
    def predict_batch(messages)             # Dá»± ÄoÃ¡n hÃ ng loáº¡t
```

### Æ¯u Äiá»m cá»§a Class
1. **Encapsulation**: ÄÃ³ng gÃ³i dá»¯ liá»u vÃ  phÆ°Æ¡ng thá»©c trong má»t Äá»i tÆ°á»£ng
2. **Reusability**: CÃ³ thá» tÃ¡i sá»­ dá»¥ng cho nhiá»u dá»± Ã¡n khÃ¡c nhau
3. **Maintainability**: Dá» báº£o trÃ¬ vÃ  má» rá»ng chá»©c nÄng
4. **Scalability**: Dá» dÃ ng thÃªm tÃ­nh nÄng má»i (nhÆ° machine learning)

### á»¨ng dá»¥ng thá»±c táº¿
- **API Service**: TÃ­ch há»£p vÃ o web service Äá» lá»c spam real-time
- **Email Filter**: Sá»­ dá»¥ng trong há» thá»ng email
- **Social Media**: Lá»c bÃ¬nh luáº­n spam trÃªn máº¡ng xÃ£ há»i
- **SMS Gateway**: Cháº·n tin nháº¯n rÃ¡c tá»± Äá»ng