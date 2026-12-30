import json, base64, pathlib, collections
from lessons import SECTIONS, L
here=pathlib.Path(__file__).parent; root=here.parent
assets=root/"assets"
def b64(n): return "data:image/jpeg;base64,"+base64.b64encode((assets/n).read_bytes()).decode()

# Realistic, Java-specific misconceptions per topic (Step 5 tests comprehension, not wording patterns).
MISCONCEPTIONS={
"Print":["println adds quotes around the text automatically","System.out is the text that gets printed"],
"println":["print and println both always move to a new line","println can only print numbers, not text"],
"Comments":["Short // comments are printed on screen","Every comment must end with a semicolon"],
"Semicolon":["A colon can end a Java statement instead of a semicolon","Semicolons are only needed right before a closing brace"],
"Strings":["Single quotes and double quotes both create a String","Text in Java does not need quotes if it has no spaces"],
"Concat":["+ between two Strings adds their lengths together","Java automatically inserts a space when joining two Strings"],
"Brackets":["Java calculates * before anything inside brackets","Brackets only need to open; closing them is optional"],
"Math print":["println prints the formula exactly as written","3 + 4 inside println is treated as text"],
"Main":["Java starts running from the first println it finds","main must be renamed for every new program"],
"Variables":["A variable box can hold two different values at the same time","= checks whether two values are equal"],
"int":["int can hold 17.5 if the variable name is short","int values must be written inside quotes"],
"double":["double is only for money, never for measurements","99.50 fits in an int because it ends with zero"],
"boolean":["boolean also accepts yes and no","1 and 0 are stored as boolean values in Java"],
"char":["char uses double quotes like a String","char can hold a whole word if it is short"],
"Operators":["% means percent, so 10 % 3 is 0.3","* is only for text, x does multiplication in Java"],
"Increment":["xp++ adds 10 because ++ is written twice","++ changes the variable name, not its value"],
"Scanner":["nextLine() reads a whole number as an int","Scanner reads input without System.in"],
"If":["if runs its block once even when the condition is false",">= means strictly greater than, never equal"],
"Else":["else runs first, then if checks the condition","Both if and else blocks always run"],
"Else-if":["else-if checks every branch and runs all that match","The final else needs its own condition in brackets"],
"Logic":["&& opens the door when only one side is true","|| needs both sides true, just like &&"],
"Not":["! makes a boolean bigger instead of flipping it","!false is still false"],
"Switch":["switch runs every case from top to bottom","default runs first before any case is checked"],
"For loop":["A for loop starting at i=1 prints 0 first","i<=3 stops before i reaches 3"],
"While":["while checks the condition only after the first run","while loops always run forever"],
"Do-while":["do-while can run zero times like a while loop","The while part of do-while comes first"],
"Break":["break only skips one round, then the loop continues","break pauses the loop until the next round"],
"Continue":["continue exits the whole loop immediately","continue restarts the loop from i=1"],
"Nested":["Nested loops add their counts instead of multiplying","The inner loop runs only once for the whole grid"],
"Methods":["A method runs by itself as soon as it is written","void means the method returns a number"],
"Parameters":["Parameters are copied back into the caller automatically","hit(20) stores 20 in a variable called hit"],
"Return":["return prints the value on screen","A method can return two values with one return"],
"Overloading":["Two methods with the same name always cause an error","Overloading only changes the return type"],
"Arrays":["Array counting starts at 1, so scores[1] is first","An array grows automatically when you add past its end"],
"Array loop":["length gives the last index of the array","for-each gives the index, not the value"],
"2D arrays":["grid[1][0] means column 1, row 0","A 2D array is just one long row"],
"ArrayList":["ArrayList has a fixed size like an array","bag.add() replaces the first item instead of adding"],
"String methods":["length() counts from 0, so Java has length 3","toUpperCase() changes the original String in place"],
"Search":["Searching stops at the first item whether it matches or not","== assigns the target value to x"],
"Classes":["A class and an object are exactly the same thing","Writing a class automatically creates one object"],
"Objects":["new deletes an object to free space","Hero h = Hero(); builds an object without new"],
"Constructor":["The constructor runs every time a method is called","A constructor must declare a return type like void"],
"Encapsulation":["private fields can be changed from any other class","A getter changes the value it returns"],
"Inheritance":["extends copies the parent class file into the child","A child class loses its own methods when it extends"],
"Polymorphism":["The variable type, not the real object, picks the method","Overriding needs a different method name"],
"Abstract":["You can create objects directly from an abstract class","abstract methods already contain their full code"],
"Interface":["Implementing an interface writes the methods for you","A class uses extends to implement an interface"],
"Exceptions":["catch runs even when nothing goes wrong","try/catch restarts the risky code forever"],
"HashMap":["HashMap keeps items in the order you added them","get() searches by value and returns the key"],
"Recursion":["Recursion needs no stopping condition","fact(n-1) makes the problem bigger each call"],
"Lambda":["-> is the minus sign followed by greater-than","A lambda must always declare its parameter types"],
"Streams":["filter() keeps the items that do NOT match","Streams change the original list in place"],
"Threads":["start() runs the task on the main thread and blocks","Calling run() directly starts a new parallel thread"],
"Singleton":["A private constructor makes unlimited copies faster","Singleton means one copy per method call"],
"Big-O":["O(n) work stays the same when n doubles","Nested loops over n items are still O(n)"],
"Binary search":["Binary search works just as well on unsorted data","Binary search checks every item from the start"],
"Stack":["pop() returns the first item pushed onto the stack","A stack is first in, first out like a queue"],
"Queue":["poll() returns the last item added to the queue","A queue is last in, first out like a stack"],
"JUnit":["A test passes as long as the code compiles","assertEquals prints the expected value instead of checking"],
"Final Boss":["A sum loop must start s at the first item, never 0","return inside a loop keeps looping after returning"],
}
def step5(title,topic,code,why,opts,a):
    wrong=[o for i,o in enumerate(opts) if i!=a]
    traps=MISCONCEPTIONS.get(topic)
    if not traps:  # checkpoints: plausible traps built from this lesson's own wrong answers
        traps=[f'The correct result here is "{wrong[0]}"',f'"{wrong[1]}" is what Java does in this code'] if len(wrong)>1 else [f'The correct result here is "{wrong[0]}"',"The order of the code does not matter here"]
    return {"t":"mcq","say":"Spot it / predict it 🔍","h":f"Quick check: which statement about {topic} is true?",
            "code":code,"opts":[why]+list(traps),"a":0,"why":why}

lessons=[]; warnings=[]
for i,r in enumerate(L):
    sec=i//11
    title,icon,topic,explain,code,q,opts,a,why,fill,chips,filla,order=r
    # --- data integrity checks ---
    for label,vals in [("options",opts),("chips",chips)]:
        assert len(vals)==len(set(vals)), f"L{i+1} {title}: duplicate {label} {vals}"
        for v in vals: assert v==v.strip() and v, f"L{i+1} {title}: whitespace/blank {label} {v!r}"
    assert fill.count("____")==1, f"L{i+1} {title}: fill must contain exactly one ____"
    assert filla in chips, f"L{i+1} {title}: fill answer not in chips"
    assert 0<=a<len(opts), f"L{i+1} {title}: answer index out of range"
    parts=order.split("|"); assert len(parts)>=2 and all(p.strip() for p in parts), f"L{i+1} {title}: bad order"
    lessons.append({"sec":sec,"icon":icon,"title":title,"topic":topic,"steps":[
      {"t":"learn","say":explain,"h":title,"p":explain,"code":code},
      {"t":"mcq","say":"Your turn 👇","h":q,"code":code,"opts":opts,"a":a,"why":why},
      {"t":"fill","say":"Tap the missing piece","h":"Complete the code","code":fill,"chips":chips,"a":filla,"why":why},
      {"t":"order","say":"Build it piece by piece","h":"Tap in order","chips":parts,"order":parts,"why":why},
      step5(title,topic,code,why,opts,a),
    ]})
assert len(lessons)==66
for les in lessons:
    assert len(les["steps"])==5
    assert les["steps"][4]["h"]!=les["steps"][1]["h"], les["title"]
    s5=les["steps"][4]["opts"]; assert len(s5)==len(set(s5))==3, (les["title"],s5)
    for bad in ("works the opposite way","ignores this completely"):
        assert not any(bad in o for o in s5), (les["title"],s5)
# answer-index distribution after runtime Fisher-Yates is uniform; source bias is neutralised by shuffling.
dist=collections.Counter(r[7] for r in L)
print("source answer-index distribution (shuffled at runtime):",dict(dist))

# --- i18n bundle: drop <lang>.json into i18n/ to add a language ---
# Schema per locale: _native, ui{}, ranks[7], quests{}, badges{unlocked,items[{name,desc}]},
# toasts{}, sections[{name,desc}], lessons{"<index>":{title,topic,steps[{say,h,p,why}]}}.
# Java code/keywords stay English; any missing key falls back to English (never a raw key).
i18n={}
for f in sorted((here/"i18n").glob("*.json")):
    i18n[f.stem]=json.loads(f.read_text())
assert "en" in i18n and len(i18n)>=20, len(i18n)
en_keys=set(i18n["en"]["ui"])
for code,loc in i18n.items():
    missing=en_keys-set(loc.get("ui",{}))
    assert not missing, f"{code} missing UI keys {missing}"
    loc.setdefault("ranks",[]); loc.setdefault("quests",{}); loc.setdefault("toasts",{})
    loc.setdefault("sections",[]); loc.setdefault("lessons",{})
    loc.setdefault("badges",{"unlocked":"Unlocked ✓","items":[]})
    assert isinstance(loc["ranks"],list) and len(loc["ranks"]) in (0,7), code
    assert isinstance(loc["sections"],list) and len(loc["sections"]) in (0,6), code
    assert isinstance(loc["badges"].get("items",[]),list) and len(loc["badges"].get("items",[])) in (0,9), code
    for idx,ov in loc["lessons"].items():
        assert idx.isdigit() and 0<=int(idx)<66, (code,idx)
        assert set(ov)<={"title","topic","steps"}, (code,idx,ov.keys())
        for st in ov.get("steps",[]): assert set(st)<={"say","h","p","why"}, (code,idx,st.keys())
en=i18n["en"]
assert len(en["ranks"])==7 and len(en["sections"])==6 and len(en["badges"]["items"])==9
assert {"daily","xp500","reach22"}<=set(en["quests"]) and len(en["toasts"])>=10
# English lesson text is generated from lessons.py so en is always complete; locales override per index.
en["lessons"]={str(i):{"title":les["title"],"topic":les["topic"],
    "steps":[{k:st[k] for k in ("say","h","p","why") if k in st} for st in les["steps"]]}
    for i,les in enumerate(lessons)}
cov={c:{"ranks":len(l["ranks"]),"quests":len(l["quests"]),"badges":len(l["badges"].get("items",[])),
        "toasts":len(l["toasts"]),"sections":len(l["sections"]),"lessons":len(l["lessons"])} for c,l in i18n.items()}
print("i18n coverage:",json.dumps(cov,ensure_ascii=False))

data=json.dumps({"sections":[{"name":s[0],"icon":s[1],"color":s[2],"desc":s[3]} for s in SECTIONS],
                 "lessons":lessons,"i18n":i18n},ensure_ascii=False)
html=(here/"template.html").read_text()
for token in ["__DATA__","__HERO__","__WORLD__","__ARENA__","__CHEST__"]:
    assert token in html, token
html=html.replace("__DATA__",data).replace("__HERO__",b64("hero.jpg")).replace("__WORLD__",b64("world_bg.jpg")).replace("__ARENA__",b64("arena_bg.jpg")).replace("__CHEST__",b64("chest.jpg"))
out=root/"index.html"; out.write_text(html)
(root/"docs").mkdir(exist_ok=True); (root/"docs/index.html").write_text(html)

# --- PWA sidecar bundle (single-file tester stays primary; these enable Add to Home Screen when hosted) ---
pwa=root; pwa.mkdir(exist_ok=True)
(pwa/"index.html").write_text(html)
(pwa/"manifest.json").write_text(json.dumps({"name":"JavaQuest — Learn Java by Playing","short_name":"JavaQuest","start_url":"./index.html","display":"standalone","background_color":"#fff8ec","theme_color":"#f97316","scope":"./","icons":[{"src":"icon-192.png","sizes":"192x192","type":"image/png","purpose":"any"},{"src":"icon-512.png","sizes":"512x512","type":"image/png","purpose":"any maskable"}]},indent=1))
(pwa/"sw.js").write_text("const C='javaquest-v1.0.2';self.addEventListener('install',e=>e.waitUntil(caches.open(C).then(c=>c.addAll(['./manifest.json','./icon-192.png','./icon-512.png'])).then(()=>self.skipWaiting())));self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==C).map(x=>caches.delete(x)))).then(()=>self.clients.claim())));self.addEventListener('fetch',e=>{if(e.request.mode==='navigate'||e.request.url.endsWith('index.html')){e.respondWith(fetch(e.request).then(r=>{const c=r.clone();caches.open(C).then(x=>x.put('./index.html',c));return r}).catch(()=>caches.match('./index.html')))}else{e.respondWith(caches.match(e.request).then(r=>r||fetch(e.request)))}});\n")
(root/"docs/sw.js").write_text((pwa/"sw.js").read_text()); (root/"docs/manifest.json").write_text((pwa/"manifest.json").read_text())
(pwa/"PWA-INSTALL.md").write_text("# JavaQuest PWA\nHost this folder (GitHub Pages/Netlify/Vercel), open it on Android/iOS, then browser menu → **Add to Home Screen / Install app**. The service worker caches the app for offline play; progress stays in localStorage. The single-file `javaquest-economy-tester.html` also works offline by itself, but browsers only allow install prompts for hosted PWAs with manifest + service worker.\n")
print(out,len(html),"lessons",len(lessons),"languages",len(i18n),"warnings",len(warnings))
