import webview
import sys
import re
import requests
import wikipediaapi

wiki = wikipediaapi.Wikipedia(user_agent='ErciyesAI/1.0', language='tr')

class Kopru:
    def __init__(self):
        self.hafiza = []

    def kapat(self):
        self.hafiza.clear()
        pencere.destroy()
        sys.exit()

    def sor(self, mesaj):
        self.hafiza.append({"kim": "sen", "metin": mesaj})
        temiz = mesaj.lower().strip()
        cevap = ""

        # 1. Günlük sohbet ve hafıza kontrolü
        if any(k in temiz for k in ["merhaba", "selam", "naber", "nasılsın"]):
            cevap = "Merhaba! Ben ErciyesAI, zirve kadar enerjik ve hazırım! Bana istediğini sorabilirsin."
        elif "adın ne" in temiz or "kimsin" in temiz:
            cevap = "Ben ErciyesAI! İki arkadaş tarafından geliştirilen masaüstü yapay zeka asistanıyım."
        elif "ne sordum" in temiz or "hafıza" in temiz:
            sorular = [m["metin"] for m in self.hafiza if m["kim"] == "sen"][:-1]
            cevap = "Az önce şunları sordun: " + (", ".join(sorular) if sorular else "Henüz bir şey sormadın!")
        else:
            # 2. Hızlı Matematik Hesaplama
            hesaplandi = False
            try:
                izinli = set("0123456789+-*/(). ")
                if all(c in izinli for c in temiz) and any(op in temiz for op in "+-*/"):
                    sonuc = eval(temiz)
                    cevap = f"İşlemin sonucu: {sonuc}"
                    hesaplandi = True
            except:
                pass

            # 3. Türkçe Akıllı Vikipedi Araması
            if not hesaplandi:
                try:
                    sayi_sorusu = any(s in temiz for s in ["kaç", "sayısı", "yılında", "ne zaman", "metre", "yaşında", "boyu", "yüksekliği"])
                    sade = re.sub(r"('nin|'nın|'nun|'nün|'in|'ın|'un|'ün|dağının|dağı'nın)", "", temiz)
                    gereksizler = ["kaç", "tane", "nedir", "kimdir", "nerededir", "ne", "zaman", "nasıl", "var", "sayısı", "boyu", "yüksekliği", "metre", "kuran", "kur'an", "boyunda"]
                    kelimeler = [k for k in re.findall(r'\w+', sade) if k not in gereksizler]
                    aranacak = " ".join(kelimeler) if kelimeler else sade

                    arama_url = "https://" + "tr.wikipedia.org" + "/w/api.php"
                    parametreler = {
                        "action": "query",
                        "list": "search",
                        "srsearch": aranacak,
                        "srlimit": 1,
                        "format": "json"
                    }
                    headers = {"User-Agent": "ErciyesAI/1.0 (contact@erciyesai.local)"}
                    yanit = requests.get(arama_url, params=parametreler, headers=headers, timeout=10).json()
                    
                    sonuclar = yanit.get("query", {}).get("search", [])
                    if sonuclar:
                        bulunan_baslik = sonuclar[0]["title"]
                        sayfa = wiki.page(bulunan_baslik)
                        if sayfa.exists():
                            tam_metin = sayfa.summary
                            cumleler = re.split(r'(?<=[.!?])\s+', tam_metin)
                            
                            secilen_ozet = ""
                            if sayi_sorusu:
                                for c in cumleler:
                                    if re.search(r'\d+', c):
                                        secilen_ozet = c
                                        break
                            
                            if not secilen_ozet:
                                secilen_ozet = " ".join(cumleler[:2])

                            cevap = f"📌 {bulunan_baslik}:\n" + secilen_ozet[:350] + ("..." if len(secilen_ozet) > 350 else "")
                except Exception as e:
                    cevap = f"Bağlantı hatası: {str(e)}"

        if not cevap:
            cevap = "Bunu tam anlayamadım, soruyu biraz daha sade yazabilir misin? (Örn: 'Erciyes Dağı kaç metre', '45 * 8')"

        self.hafiza.append({"kim": "ai", "metin": cevap})
        return cevap

html_icerik = """
<!DOCTYPE html>
<html lang="tr">
<head>
<meta charset="UTF-8">
<style>
  * { box-sizing: border-box; margin: 0; padding: 0; font-family: 'Segoe UI', sans-serif; }
  body {
    background: #0F172A;
    color: #F8FAFC;
    border: 2px solid #38BDF8;
    border-radius: 16px;
    height: 100vh;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    padding: 12px;
    overflow: hidden;
  }
  .ust-bar {
    display: flex;
    align-items: center;
    gap: 12px;
    cursor: move;
    padding-bottom: 6px;
    border-bottom: 1px solid #1E293B;
  }
  .elmas {
    width: 34px;
    height: 34px;
    background: #38BDF8;
    border: 2px solid #F8FAFC;
    transform: rotate(45deg);
    display: flex;
    align-items: center;
    justify-content: center;
    margin: 6px;
    flex-shrink: 0;
  }
  .gozler { transform: rotate(-45deg); display: flex; gap: 5px; }
  .goz { width: 6px; height: 8px; background: #0F172A; border-radius: 50%; position: relative; }
  .goz::after { content: ''; width: 2px; height: 2px; background: #F8FAFC; border-radius: 50%; position: absolute; top: 1px; left: 1px; }
  .baslik { font-weight: bold; color: #38BDF8; font-size: 15px; }
  .alt-yazi { font-size: 10px; color: #94A3B8; }
  
  #sohbet {
    flex: 1;
    overflow-y: auto;
    display: flex;
    flex-direction: column;
    gap: 8px;
    padding: 8px 4px;
  }
  .mesaj {
    padding: 8px 10px;
    border-radius: 10px;
    font-size: 12.5px;
    line-height: 1.4;
    max-width: 88%;
    white-space: pre-line;
    word-wrap: break-word;
  }
  .sen {
    background: #F97316;
    color: white;
    align-self: flex-end;
    border-bottom-right-radius: 2px;
  }
  .ai {
    background: #1E293B;
    color: #F8FAFC;
    align-self: flex-start;
    border-bottom-left-radius: 2px;
  }

  .giris-alani { display: flex; gap: 6px; padding-top: 4px; }
  input { flex: 1; background: #1E293B; border: none; color: #F8FAFC; padding: 8px 10px; border-radius: 8px; outline: none; font-size: 13px; }
  button { background: #F97316; color: white; border: none; padding: 8px 14px; border-radius: 8px; font-weight: bold; cursor: pointer; }
  button:hover { background: #EA580C; }
</style>
</head>
<body>
  <div class="ust-bar pywebview-drag-region">
    <div class="elmas"><div class="gozler"><div class="goz"></div><div class="goz"></div></div></div>
    <div>
      <div class="baslik">ErciyesAI</div>
      <div class="alt-yazi">Sürükle • Kapatmak için 'kapat' yaz</div>
    </div>
  </div>

  <div id="sohbet">
    <div class="mesaj ai">Merhaba! Ben ErciyesAI. Sohbet boyunca konuşmalarımızı hafızamda tutarım, <b>'kapat'</b> yazdığında her şeyi silip kapanırım!</div>
  </div>

  <div class="giris-alani">
    <input type="text" id="mesaj" placeholder="Bir şey yaz..." autofocus onkeydown="if(event.key==='Enter') gonder()">
    <button onclick="gonder()">Sor</button>
  </div>

  <script>
    const sohbetAlani = document.getElementById('sohbet');

    function baloncukEkle(kim, metin) {
      const div = document.createElement('div');
      div.className = 'mesaj ' + kim;
      div.innerText = metin;
      sohbetAlani.appendChild(div);
      sohbetAlani.scrollTop = sohbetAlani.scrollHeight;
      return div;
    }

    async function gonder() {
      const kutu = document.getElementById('mesaj');
      const metin = kutu.value.trim();
      if (!metin) return;

      if (metin.toLowerCase() === 'kapat') {
        sohbetAlani.innerHTML = '';
        window.pywebview.api.kapat();
        return;
      }

      kutu.value = '';
      baloncukEkle('sen', metin);
      const dusunuyorBalonu = baloncukEkle('ai', 'ErciyesAI düşünüyor... 🤔');

      const yanit = await window.pywebview.api.sor(metin);
      dusunuyorBalonu.innerText = yanit;
      sohbetAlani.scrollTop = sohbetAlani.scrollHeight;
    }
  </script>
</body>
</html>
"""

if __name__ == '__main__':
    kopru = Kopru()
    pencere = webview.create_window(
        'ErciyesAI',
        html=html_icerik,
        js_api=kopru,
        width=330,
        height=380,
        frameless=True,
        on_top=True
    )
    webview.start()
