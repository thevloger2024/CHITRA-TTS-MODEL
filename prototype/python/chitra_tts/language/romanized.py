"""Offline Romanized-Hindi to Devanagari transliteration.

Common colloquial forms are lexicalized. The grapheme fallback is explicitly
approximate; uncertain and English tokens are preserved rather than corrected.
"""
from __future__ import annotations

import re
from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class TransliterationResult:
    original_text: str
    transliterated_text: str
    converted_tokens: tuple[str, ...]
    unsupported_tokens: tuple[str, ...]
    warnings: tuple[str, ...] = ()


ROMAN_HINDI_LEXICON = {
    "namaste":"नमस्ते","namaskar":"नमस्कार","pranam":"प्रणाम",
    "aap":"आप","ap":"आप","aapka":"आपका","aapki":"आपकी","aapke":"आपके",
    "tum":"तुम","tumhara":"तुम्हारा","main":"मैं","mai":"मैं","mein":"में","me":"में",
    "mujhe":"मुझे","mujhko":"मुझको","mera":"मेरा","meri":"मेरी","mere":"मेरे",
    "ham":"हम","hum":"हम","hai":"है","hain":"हैं","hoon":"हूँ","hu":"हूँ",
    "ho":"हो","hoga":"होगा","hogi":"होगी","honge":"होंगे",
    "kya":"क्या","kyon":"क्यों","kyun":"क्यों","kaise":"कैसे","kaisa":"कैसा","kaisi":"कैसी",
    "kab":"कब","kahan":"कहाँ","kidhar":"किधर","kaun":"कौन","kisko":"किसको",
    "nahi":"नहीं","nahin":"नहीं","mat":"मत","haan":"हाँ","han":"हाँ","ji":"जी",
    "acha":"अच्छा","accha":"अच्छा","achha":"अच्छा","theek":"ठीक","thik":"ठीक",
    "bahut":"बहुत","bohot":"बहुत","zyada":"ज़्यादा","shukriya":"शुक्रिया",
    "dhanyavaad":"धन्यवाद","kripya":"कृपया","karo":"करो","kar":"कर","karna":"करना",
    "karta":"करता","karte":"करते","karti":"करती","karlo":"कर लो","kiye":"किए",
    "kiya":"किया","raha":"रहा","rahe":"रहे","rahi":"रही","tha":"था","thi":"थी","the":"थे",
    "aaj":"आज","kal":"कल","abhi":"अभी","phir":"फिर","jaldi":"जल्दी","dheere":"धीरे",
    "sahi":"सही","galat":"गलत","pura":"पूरा","poora":"पूरा","puura":"पूरा",
    "kaam":"काम","naam":"नाम","ghar":"घर","paani":"पानी","pani":"पानी","dil":"दिल",
    "dost":"दोस्त","pyar":"प्यार","pyaar":"प्यार","bhai":"भाई","behen":"बहन",
    "zindagi":"ज़िंदगी","samay":"समय","waqt":"वक़्त","bol":"बोल","bolo":"बोलो",
    "bolna":"बोलना","sun":"सुन","suno":"सुनो","dekho":"देखो","dekh":"देख",
    "samjho":"समझो","samajh":"समझ","samajhna":"समझना","banao":"बनाओ","bana":"बना",
    "likho":"लिखो","padho":"पढ़ो","seekho":"सीखो","chahiye":"चाहिए","chahie":"चाहिए",
    "liye":"लिए","ke":"के","ki":"की","ka":"का","ko":"को","se":"से","par":"पर","per":"पर",
    "aur":"और","ya":"या","bhi":"भी","hi":"ही","to":"तो","tak":"तक","lekin":"लेकिन",
    "magar":"मगर","kyunki":"क्योंकि","kyonki":"क्योंकि","agar":"अगर","jab":"जब","tab":"तब",
    "is":"इस","iska":"इसका","iski":"इसकी","us":"उस","unka":"उनका","unki":"उनकी",
    "ye":"ये","yeh":"यह","vo":"वो","woh":"वह","yahan":"यहाँ","wahan":"वहाँ",
    "sab":"सब","sabhi":"सभी","kuch":"कुछ","acchi":"अच्छी","achhe":"अच्छे",
    "jaana":"जाना","jao":"जाओ","jaunga":"जाऊँगा","jaungi":"जाऊँगी",
    "rahega":"रहेगा","rahegi":"रहेगी","chalo":"चलो","chala":"चला","chali":"चली",
    "sunna":"सुनना","boliye":"बोलिए","hindi":"हिंदी","kshama":"क्षमा",
}
ENGLISH_WORDS=frozenset({
    "a","about","after","all","am","an","and","app","are","as","at","be","because",
    "can","chatgpt","code","do","done","for","from","good","hello","help","hey",
    "i","in","is","it","language","let","me","model","my","name","no","not","of",
    "ok","on","or","please","project","ready","right","software","super","system",
    "text","thank","thanks","that","the","this","to","tts","very","voice","we",
    "what","with","yes","you","your","offline",
})
_CONSONANTS={
    "ksh":"क्ष","chh":"छ","tth":"ठ","ddh":"ढ","shh":"ष","sh":"श",
    "kh":"ख","gh":"घ","ch":"च","jh":"झ","th":"थ","dh":"ध","ph":"फ","bh":"भ",
    "ng":"ङ","ny":"ञ","gy":"ज्ञ","jn":"ज्ञ","tr":"त्र","dr":"द्र",
    "k":"क","g":"ग","c":"क","j":"ज","t":"त","d":"द","n":"न","p":"प","b":"ब",
    "m":"म","y":"य","r":"र","l":"ल","v":"व","w":"व","s":"स","h":"ह",
    "f":"फ़","z":"ज़","q":"क़","x":"क्स",
}
_VOWELS={
    "aa":("आ","ा"),"ii":("ई","ी"),"ee":("ई","ी"),"uu":("ऊ","ू"),
    "oo":("ऊ","ू"),"ai":("ऐ","ै"),"au":("औ","ौ"),"ri":("ऋ","ृ"),
    "a":("अ",""),"i":("इ","ि"),"u":("उ","ु"),"e":("ए","े"),"o":("ओ","ो"),
}
_TOKEN_RE=re.compile(r"[A-Za-z]+(?:['’][A-Za-z]+)?|[^A-Za-z]+")


def _longest(mapping: dict[str, object], text: str, index: int):
    for width in range(min(3,len(text)-index),0,-1):
        key=text[index:index+width]
        if key in mapping:
            return key,mapping[key]
    return None,None


def transliterate_word(word: str) -> tuple[str,str]:
    token=word.casefold()
    if token in ROMAN_HINDI_LEXICON:
        return ROMAN_HINDI_LEXICON[token],"lexicon"
    if token in ENGLISH_WORDS:
        return word,"preserved"
    if not token.isalpha() or "q" in token or "x" in token:
        return word,"unsupported"
    out=[]
    i=0
    open_consonant=False
    recognized=0
    while i<len(token):
        key,cons=_longest(_CONSONANTS,token,i)
        if cons is not None:
            if open_consonant:
                out.append("्")
            out.append(cons)
            i+=len(key)
            recognized+=len(key)
            open_consonant=True
            vowel_key,vowel=_longest(_VOWELS,token,i)
            if vowel is not None:
                if vowel_key=="a":
                    i+=1
                else:
                    out.append(vowel[1])
                    i+=len(vowel_key)
                open_consonant=False
            continue
        vowel_key,vowel=_longest(_VOWELS,token,i)
        if vowel is not None:
            if open_consonant:
                if vowel_key!="a":
                    out.append(vowel[1])
                open_consonant=False
            else:
                out.append(vowel[0])
            i+=len(vowel_key)
            recognized+=len(vowel_key)
            continue
        return word,"unsupported"
    if not out or recognized<max(2,len(token)//2):
        return word,"unsupported"
    return "".join(out),"rule_based_ambiguous"


def transliterate_romanized_hindi(text: str, *, all_latin: bool=False) -> TransliterationResult:
    converted=[]
    unsupported=[]
    def replace(match: re.Match[str]) -> str:
        token=match.group(0)
        if not token.isascii() or not token.isalpha():
            return token
        folded=token.casefold()
        if not all_latin and folded not in ROMAN_HINDI_LEXICON:
            return token
        if folded in ENGLISH_WORDS and folded not in ROMAN_HINDI_LEXICON:
            return token
        value,status=transliterate_word(token)
        if status=="unsupported":
            unsupported.append(token)
            return token
        if status!="preserved":
            converted.append(token)
        return value
    output="".join(replace(m) for m in _TOKEN_RE.finditer(text))
    warnings=[]
    if unsupported:
        warnings.append("Some Roman tokens were preserved because their Hindi reading is ambiguous or unsupported.")
    if any(token.casefold() not in ROMAN_HINDI_LEXICON for token in converted):
        warnings.append("Rule-based Roman-to-Devanagari conversion is approximate; verify ambiguous spellings.")
    if not converted:
        warnings.append("No Roman Hindi words were confidently converted.")
    return TransliterationResult(text,output,tuple(converted),tuple(unsupported),tuple(warnings))
