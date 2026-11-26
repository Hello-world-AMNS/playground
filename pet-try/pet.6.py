import json
import requests
def return_item(path,default):
    try:
        with open(path,"r",encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return default
    except json.decoder.JSONDecodeError:
        return default

cfg = return_item("secret.json", {})
key = cfg["deepseek_key"]
if not key:
    print("Not a key")
    raise SystemExit

def save_json(path,data):                         #把给的数据调进去
    with open(path,"w",encoding="utf-8") as f:
        json.dump(data,f,ensure_ascii=False,indent=4)

def load_json(path):
    with open(path,"r",encoding="utf-8") as f:
        return json.load(f)

def make_msg(role,text):
    if role in ["user","assistant","system"]:
        return {"role":role,"content":text}
    else:
        raise ValueError(f"非法的role:{role}"+'只允许["user","assistant","system"]')

def chat(history):
    url = "https://api.deepseek.com/v1/chat/completions"
    headers = {"Authorization":f"Bearer "+key}
    payload = {"model":"deepseek-chat",
               "messages":history
               }
    r = requests.post(url,headers=headers,json=payload,timeout=40)
    r.raise_for_status()
    return r.json()["choices"][0]["message"]["content"]

def talk(path,text):
    notes=return_item(path,[])
    if not notes or notes[0].get("role") != "system":
        notes.insert(0, make_msg("system", "你是一只香香软软，可可爱爱的萝莉猫娘，最听user的话，最喜欢user"))
    notes.append({"role":"user","content":text})
    reply=chat(notes)
    notes.append({"role":"assistant","content":reply})
    save_json(path,notes)
    return reply

def main():
    while True:
        text=input("user:")
        if text in ("quit","exit"):
            break
        print("cutecat:",talk("kfc2.json",text))

main()