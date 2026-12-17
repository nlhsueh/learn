#!/usr/bin/env python3
"""
Generate 6 Japanese and 6 Korean visual flashcard decks (72 items each)
reusing the 72 high-resolution photos in Taiwanese/images/{topic}/{slug}.jpg,
and synthesize crisp native MP3 audio via edge-tts (NanamiNeural / SunHiNeural).
"""
import asyncio
import json
import os
from pathlib import Path
import edge_tts

ROOT = Path(__file__).resolve().parent.parent

TOPICS = [
    {
        "num": "01",
        "key": "food",
        "icon": "🍚",
        "zh_title": "日常食物",
        "jp_title": "毎日の食べ物",
        "kr_title": "일상 음식",
        "items": [
            {
                "slug": "rice", "zhWord": "白飯", "zhSent": "這碗白飯很香。",
                "jp": ("ご飯", "ごはん", "gohan", "このご飯はとてもいい香りです。", "このごはんはとてもいいかおりです。", "Kono gohan wa totemo ii kaori desu."),
                "kr": ("밥", "bap", "이 밥은 정말 맛있어요.", "I babeun jeongmal masisseoyo."),
            },
            {
                "slug": "noodles", "zhWord": "麵條", "zhSent": "我今天中午吃湯麵。",
                "jp": ("麺", "めん", "men", "今日のお昼は温かい麺を食べます。", "きょうのおひるはあたたかいめんをたべます。", "Kyou no ohiru wa atatakai men o tabemasu."),
                "kr": ("국수", "guksu", "오늘 점심에 따뜻한 국수를 먹어요.", "Oneul jeomsime ttatteuthan guksureul meogeoyo."),
            },
            {
                "slug": "egg", "zhWord": "雞蛋", "zhSent": "早上吃一顆荷包蛋。",
                "jp": ("卵", "たまご", "tamago", "朝ごはんに目玉焼きを一つ食べます。", "あさごはんにめだまやきをひとつたべます。", "Asagohan ni medamayaki o hitotsu tabemasu."),
                "kr": ("달걀", "dalgyal", "아침에 달걀프라이를 하나 먹어요.", "Achime dalgyalpeuraireul hana meogeoyo."),
            },
            {
                "slug": "vegetables", "zhWord": "青菜", "zhSent": "每天都要多吃青菜。",
                "jp": ("野菜", "やさい", "yasai", "毎日たくさん野菜を食べましょう。", "まいにちたくさんやさいをたべましょう。", "Mainichi takusan yasai o tabemashou."),
                "kr": ("채소", "chaeso", "매일 채소를 많이 먹어야 해요.", "Maeil chaesoreul mani meogeoya haeyo."),
            },
            {
                "slug": "fish", "zhWord": "魚肉", "zhSent": "這條魚很新鮮。",
                "jp": ("魚", "さかな", "sakana", "この魚はとても新鮮です。", "このさかなはとてもしんせんです。", "Kono sakana wa totemo shinsen desu."),
                "kr": ("생선", "saengseon", "이 생선은 아주 신선해요.", "I saengseoneun aju sinseonhaeyo."),
            },
            {
                "slug": "pork", "zhWord": "豬肉", "zhSent": "這盤滷豬肉很好吃。",
                "jp": ("豚肉", "ぶたにく", "butaniku", "この角煮はとても美味しいです。", "このかくにはとてもおいしいです。", "Kono kakuni wa totemo oishii desu."),
                "kr": ("돼지고기", "dwaejigogi", "이 돼지고기 요리는 정말 맛있어요.", "I dwaejigogi yorineun jeongmal masisseoyo."),
            },
            {
                "slug": "soup", "zhWord": "熱湯", "zhSent": "喝一碗熱湯真舒服。",
                "jp": ("スープ", "すーぷ", "suupu", "温かいスープを飲むとほっとします。", "あたたかいすーぷをのむとほっとします。", "Atatakai suupu o nomu to hotto shimasu."),
                "kr": ("국", "guk", "따뜻한 국을 마시면 정말 좋아요.", "Ttatteuthan gugeul masimyeon jeongmal joayo."),
            },
            {
                "slug": "tea", "zhWord": "熱茶", "zhSent": "泡一壺好茶和朋友聊天。",
                "jp": ("お茶", "おちゃ", "ocha", "美味しいお茶を淹れて友達と話します。", "おいしいおちゃをいれてともだちとはなします。", "Oishii ocha o irete tomodachi to hanashimasu."),
                "kr": ("차", "cha", "향기로운 차를 마시며 친구와 이야기해요.", "Hyanggiroun chareul masimyeo chinguwa iyagihaeyo."),
            },
            {
                "slug": "water", "zhWord": "開水", "zhSent": "多喝溫開水身體健康。",
                "jp": ("お水", "おみず", "omizu", "お水をたくさん飲むと元気になります。", "おみずをたくさんのむとげんきになります。", "Omizu o takusan nomu to genki ni narimasu."),
                "kr": ("물", "mul", "물을 많이 마시면 건강해져요.", "Mureul mani masimyeon geonganghaejyeoyo."),
            },
            {
                "slug": "apple", "zhWord": "蘋果", "zhSent": "這顆蘋果又甜又脆。",
                "jp": ("りんご", "りんご", "ringo", "このりんごは甘くてシャキシャキです。", "このりんごはあまくてしゃきしゃきです。", "Kono ringo wa amakute shakishaki desu."),
                "kr": ("사과", "sagwa", "이 사과는 달콤하고 아삭아삭해요.", "I sagwaneun dalkomhago asagasakhaeyo."),
            },
            {
                "slug": "banana", "zhWord": "香蕉", "zhSent": "台灣的香蕉香甜好吃。",
                "jp": ("バナナ", "ばなな", "banana", "台湾のバナナは甘くて美味しいです。", "たいわんのばななはあまくておいしいです。", "Taiwan no banana wa amakute oishii desu."),
                "kr": ("바나나", "banana", "대만 바나나는 달콤하고 맛있어요.", "Daeman banananeun dalkomhago masisseoyo."),
            },
            {
                "slug": "watermelon", "zhWord": "西瓜", "zhSent": "夏天吃冰西瓜最消暑。",
                "jp": ("スイカ", "すいか", "suika", "夏に冷たいスイカを食べると最高です。", "なつにつめたいすいかをたべるとさいこうです。", "Natsu ni tsumetai suika o taberu to saikou desu."),
                "kr": ("수박", "subak", "여름에 시원한 수박을 먹으면 최고예요.", "Yeoreume siwonhan subageul meogeumyeon choegoyeyo."),
            },
        ],
    },
    {
        "num": "02",
        "key": "stocks",
        "icon": "📈",
        "zh_title": "台灣企業與理財",
        "jp_title": "台湾企業と資産運用",
        "kr_title": "대만 기업과 재테크",
        "items": [
            {
                "slug": "tsmc", "zhWord": "台積電", "zhSent": "台積電是台灣之光。",
                "jp": ("TSMC", "てぃーえすえむしー", "TSMC (Taiwan Sekitai)", "TSMCは台湾の誇りです。", "てぃーえすえむしーはたいわんのほこりです。", "TSMC wa Taiwan no hokori desu."),
                "kr": ("TSMC", "TSMC (대만반도체)", "TSMC는 대만의 자랑이에요.", "TSMCneun Daemanui jarangieyo."),
            },
            {
                "slug": "honhai", "zhWord": "鴻海", "zhSent": "鴻海製造很多手機與電動車。",
                "jp": ("鴻海", "ほんはい", "Honhai", "鴻海はスマホや電気自動車を作っています。", "ほんはいはすまほやでんきじどうしゃをつくっています。", "Honhai wa sumaho ya denki jidousha o tsukutte imasu."),
                "kr": ("훙하이", "Hunghai (폭스콘)", "훙하이는 스마트폰과 전기차를 만들어요.", "Hunghaineun seumateupongwa jeongichareul mandeureoyo."),
            },
            {
                "slug": "mediatek", "zhWord": "聯發科", "zhSent": "聯發科設計很厲害的晶片。",
                "jp": ("メディアテック", "めでぃあてっく", "Mediatekku", "メディアテックは優秀なチップを設計します。", "めでぃあてっくはゆうしゅうなちっぷをせっけいします。", "Mediatekku wa yuushuu na chippu o sekkei shimasu."),
                "kr": ("미디어텍", "Midieotek", "미디어텍은 뛰어난 반도체를 설계해요.", "Midieotegeun ttwieonan bandocheleul seolgyehaeyo."),
            },
            {
                "slug": "cht", "zhWord": "中華電信", "zhSent": "中華電信讓大家網路順暢。",
                "jp": ("中華電信", "ちゅうかでんしん", "Chuuka Denshin", "中華電信のおかげでネットが快適です。", "ちゅうかでんしんのおかげでねっとがかいてきです。", "Chuuka Denshin no okage de netto ga kaiteki desu."),
                "kr": ("중화전신", "Junghwa Jeonsin", "중화전신 덕분에 인터넷이 빨라요.", "Junghwa Jeonsin deokbune inteonesi ppallayo."),
            },
            {
                "slug": "fubon", "zhWord": "富邦金", "zhSent": "富邦金提供親切的理財服務。",
                "jp": ("富邦フィナンシャル", "ふぼんふぃなんしゃる", "Fubon Finansharu", "富邦は親切な金融サービスを提供します。", "ふぼんはしんせつなきんゆうさーびすをていきょうします。", "Fubon wa shinsetsu na kinyuu saabisu o teikyou shimasu."),
                "kr": ("푸방금융", "Pubang Geumyung", "푸방금융은 친절한 금융 서비스를 제공해요.", "Pubang Geumyungeun chinjeolhan geumyung seobiseureul jegonghaeyo."),
            },
            {
                "slug": "cathay", "zhWord": "國泰金", "zhSent": "國泰金的綠色大樹標誌很好認。",
                "jp": ("キャセイ金融", "きゃせいきんゆう", "Kyasei Kinyuu", "緑の大きな木のマークがとても分かりやすいです。", "みどりのおおきなきのまーくがとてもわかりやすいです。", "Midori no ookina ki no maaku ga totemo wakariyasui desu."),
                "kr": ("캐세이금융", "Kaesei Geumyung", "초록색 큰 나무 로고가 아주 눈에 띄어요.", "Choroksaek keun namu rogoga aju nune ttuieoyo."),
            },
            {
                "slug": "evergreen", "zhWord": "長榮海運", "zhSent": "長榮貨櫃輪航向全世界。",
                "jp": ("エバーグリーン", "えばーぐりーん", "Ebaaguriin", "エバーグリーンは世界中に貨物を運びます。", "えばーぐりーんはせかいじゅうにかもつをはこびます。", "Ebaaguriin wa sekaijuu ni kamotsu o hakobimasu."),
                "kr": ("에버그린 해운", "Ebeogeurin Haeun", "에버그린 선박은 전 세계로 항해해요.", "Ebeogeurin seonbageun jeon segyero hanghaehaeyo."),
            },
            {
                "slug": "fpc", "zhWord": "台塑", "zhSent": "台塑是歷史悠久的工業集團。",
                "jp": ("台湾プラスチック", "たいわんぷらすちっく", "Taiwan Purasuchikku", "長い歴史を持つ有名な工業グループです。", "ながいれきしをもつゆうめいなこうぎょうぐるーぷです。", "Nagai rekishi o motsu yuumei na kougyou guruupu desu."),
                "kr": ("대만플라스틱", "Daeman Peullaseutik", "오랜 역사를 가진 유명한 기업이에요.", "Oraen yeoksareul gajin yumyeonghan gieobieyo."),
            },
            {
                "slug": "csc", "zhWord": "中鋼", "zhSent": "中鋼的鋼鐵品質很可靠。",
                "jp": ("中国鋼鉄", "ちゅうごくこうてつ", "Chuugoku Koutetsu", "丈夫で信頼できる鉄鋼を作っています。", "じょうぶでしんらいできるてっこうをつくっています。", "Joubu de shinrai dekiru tekkou o tsukutte imasu."),
                "kr": ("중강철강", "Junggang Cheolgang", "튼튼하고 믿을 수 있는 철강을 만들어요.", "Teunteunhago mideul su inneun cheolgangeul mandeureoyo."),
            },
            {
                "slug": "uni", "zhWord": "統一企業", "zhSent": "統一超商就在家附近真方便。",
                "jp": ("統一企業", "とういつきぎょう", "Touitsu Kigyou", "近くにコンビニがあってとても便利です。", "ちかくにこんびにがあってとてもべんりです。", "Chikaku ni konbini ga atte totemo benri desu."),
                "kr": ("통일기업", "Tongil Gieop", "집 근처에 편의점이 있어서 정말 편해요.", "Jip geuncheoe pyeonuijeomi isseoseo jeongmal pyeonhaeyo."),
            },
            {
                "slug": "dividend", "zhWord": "配息", "zhSent": "領到股息感覺很開心。",
                "jp": ("配当金", "はいとうきん", "haitoukin", "配当金を受け取るととても嬉しいです。", "はいとうきんをうけとるととてもうれしいです。", "Haitoukin o uketoru to totemo ureshii desu."),
                "kr": ("배당금", "baedanggeum", "배당금을 받으면 기분이 정말 좋아요.", "Baedanggeumeul badeumyeon gibuni jeongmal joayo."),
            },
            {
                "slug": "limitup", "zhWord": "漲停板", "zhSent": "股票上漲讓人心情愉快。",
                "jp": ("ストップ高", "すとっぷだか", "sutoppu-daka", "株価が上がると気持ちも明るくなります。", "かぶかがあがるときもちもあかるくなります。", "Kabuka ga agaru to kimochi mo akaruku narimasu."),
                "kr": ("상한가", "sanghanga", "주가가 오르면 기분이 참 상쾌해요.", "Jukgaga oreumyeon gibuni cham sangkwaehaeyo."),
            },
        ],
    },
    {
        "num": "03",
        "key": "home",
        "icon": "🛋️",
        "zh_title": "家中物品",
        "jp_title": "家の中の物",
        "kr_title": "집 안의 물건",
        "items": [
            {
                "slug": "phone", "zhWord": "手機", "zhSent": "用手機和家人視訊真開心。",
                "jp": ("スマホ", "すまほ", "sumaho", "スマホで家族とビデオ通話して楽しいです。", "すまほでかぞくとびでおつうわしてたのしいです。", "Sumaho de kazoku to bideo tsuuwa shite tanoshii desu."),
                "kr": ("휴대폰", "hyudaepon", "휴대폰으로 가족과 영상 통화해서 기뻐요.", "Hyudaepeuneuro gajokgwa yeongsang tonghwahaeseo gippeoyo."),
            },
            {
                "slug": "tv", "zhWord": "電視", "zhSent": "晚上和家人一起看電視真輕鬆。",
                "jp": ("テレビ", "てれび", "terebi", "夜に家族とテレビを見てリラックスします。", "よるにかぞくとてれびをみてりらっくすします。", "Yoru ni kazoku to terebi o mite rirakkusu shimasu."),
                "kr": ("텔레비전", "tellebijeon", "저녁에 가족과 함께 텔레비전을 봐요.", "Jeonyeoge gajokgwa hamkke tellebijeoneul bwayo."),
            },
            {
                "slug": "fridge", "zhWord": "冰箱", "zhSent": "冰箱裡冰著新鮮水果。",
                "jp": ("冷蔵庫", "れいぞうこ", "reizouko", "冷蔵庫に新鮮なフルーツが入っています。", "れいぞうこにしんせんなふるーつがはいっています。", "Reizouko ni shinsen na furuutsu ga haitte imasu."),
                "kr": ("냉장고", "naengjanggo", "냉장고에 신선한 과일이 가득해요.", "Naengjanggoe sinseonhan gwairi gadeukhaeyo."),
            },
            {
                "slug": "ac", "zhWord": "冷氣", "zhSent": "夏天吹冷氣真涼快。",
                "jp": ("エアコン", "えあこん", "eakon", "夏にエアコンをつけると涼しくて快適です。", "なつにえあこんをつけるとすずしくてかいてきです。", "Natsu ni eakon o tsukeru to suzushikute kaiteki desu."),
                "kr": ("에어컨", "eeokeon", "여름에 에어컨을 켜면 아주 시원해요.", "Yeoreume eeokeoneul kyeomyeon aju siwonhaeyo."),
            },
            {
                "slug": "fan", "zhWord": "電風扇", "zhSent": "微風吹來好舒服。",
                "jp": ("扇風機", "せんぷうき", "senpuuki", "扇風機のやさしい風がとても気持ちいいです。", "せんぷうきのやさしいかぜがとてもきもちいいです。", "Senpuuki no yasashii kaze ga totemo kimochi ii desu."),
                "kr": ("선풍기", "seonpunggi", "선풍기 바람이 살랑살랑 참 시원해요.", "Seonpunggi barami sallangsallang cham siwonhaeyo."),
            },
            {
                "slug": "glasses", "zhWord": "眼鏡", "zhSent": "戴上眼鏡看書好清楚。",
                "jp": ("めがね", "めがね", "megane", "めがねをかけると本がよく見えます。", "めがねをかけるとほんがよくみえます。", "Megane o kakeru to hon ga yoku miemasu."),
                "kr": ("안경", "angyeong", "안경을 쓰면 책이 아주 잘 보여요.", "Angyeongeul sseumyeon chaegi aju jal boyeoyo."),
            },
            {
                "slug": "keys", "zhWord": "鑰匙", "zhSent": "出門前把鑰匙放進口袋。",
                "jp": ("鍵", "かぎ", "kagi", "出かける前に鍵をポケットに入れます。", "でかけるまえにかぎをぽけっとにいれます。", "Dekakeru mae ni kagi o poketto ni iremasu."),
                "kr": ("열쇠", "yeolsoe", "나가기 전에 열쇠를 꼭 챙겨요.", "Nagagi jeone yeolsoereul kkok chaenggyeoyo."),
            },
            {
                "slug": "clock", "zhWord": "時鐘", "zhSent": "客廳的時鐘走得很準時。",
                "jp": ("時計", "とけい", "tokei", "リビングの時計はとても正確です。", "りびんぐのとけいはとてもせいかくです。", "Ribingu no tokei wa totemo seikaku desu."),
                "kr": ("시계", "sigye", "거실 시계가 아주 정확하게 잘 가요.", "Geosil sigyega aju jeonghwakhage jal gayo."),
            },
            {
                "slug": "plant", "zhWord": "盆栽", "zhSent": "陽台的綠色盆栽充滿朝氣。",
                "jp": ("観葉植物", "かんようしょくぶつ", "kanyou shokubutsu", "ベランダの緑の植物を見ると元気が出ます。", "べらんだのみどりのしょくぶつをみるとげんきがでます。", "Beranda no midori no shokubutsu o miru to genki ga demasu."),
                "kr": ("화분", "hwabun", "베란다의 초록 화분을 보면 기분이 좋아요.", "Berandaui chorok hwabuneul bomyeon gibuni joayo."),
            },
            {
                "slug": "umbrella", "zhWord": "雨傘", "zhSent": "出門帶把雨傘好安心。",
                "jp": ("傘", "かさ", "kasa", "傘を持って出かけると安心です。", "かさをもってでかけるとあんしんです。", "Kasa o motte dekakeru to anshin desu."),
                "kr": ("우산", "usan", "우산을 챙겨 나가면 마음이 든든해요.", "Usaneul chaenggyeo nagamyeon maeumi deundeunhaeyo."),
            },
            {
                "slug": "sofa", "zhWord": "沙發", "zhSent": "坐在軟軟的沙發上休息真好。",
                "jp": ("ソファ", "そふぁ", "sofa", "やわらかいソファで休むと幸せです。", "やわらかいそふぁでやすむとしあわせです。", "Yawarakai sofa de yasumu to shiawase desu."),
                "kr": ("소파", "sopa", "푹신한 소파에 앉아 쉬니 참 좋아요.", "Puksinhan sopae anja swini cham joayo."),
            },
            {
                "slug": "pillow", "zhWord": "枕頭", "zhSent": "這顆枕頭讓我睡得很香甜。",
                "jp": ("枕", "まくら", "makura", "この枕のおかげでぐっすり眠れます。", "このまくらのおかげでぐっすりねむれます。", "Kono makura no okage de gussuri nemuremasu."),
                "kr": ("베개", "begae", "이 베개 덕분에 매일 푹 잘 자요.", "I begae deokbune maeil puk jal jayo."),
            },
        ],
    },
    {
        "num": "04",
        "key": "places",
        "icon": "🗺️",
        "zh_title": "台灣地名與世界國家",
        "jp_title": "台湾の地名と世界の国",
        "kr_title": "대만 지명과 세계 나라",
        "items": [
            {
                "slug": "taichung", "zhWord": "台中", "zhSent": "台中天氣溫暖，太陽餅真好吃。",
                "jp": ("台中", "たいちゅう", "Taichuu", "台中は暖かくて、太陽餅がとても美味しいです。", "たいちゅうはあたたかくて、たいようもちがとてもおいしいです。", "Taichuu wa atatakakute, taiyoumochi ga totemo oishii desu."),
                "kr": ("타이중", "Taijung", "타이중은 날씨가 따뜻하고 태양병이 맛있어요.", "Taijungeun nalssiga ttatteuthago taeyangbyeongi masisseoyo."),
            },
            {
                "slug": "kaohsiung", "zhWord": "高雄", "zhSent": "高雄的港灣風景非常迷人。",
                "jp": ("高雄", "たかお", "Takao", "高雄の港の景色はとても美しいです。", "たかおのみなとのけしきはとてもうつくしいです。", "Takao no minato no keshiki wa totemo utsukushii desu."),
                "kr": ("가오슝", "Gaosyung", "가오슝의 항구 풍경은 정말 아름다워요.", "Gaosyungui hanggu punggyeongeun jeongmal areumdawoyo."),
            },
            {
                "slug": "hsinchu", "zhWord": "新竹", "zhSent": "新竹的貢丸和米粉遠近馳名。",
                "jp": ("新竹", "しんちく", "Shinchiku", "新竹のビーフンと肉団子スープが名物です。", "しんちくのびーふんとにくだんごすーぷがめいぶつです。", "Shinchiku no biifun to nikudango suupu ga meibutsu desu."),
                "kr": ("신주", "Sinju", "신주는 쌀국수와 완자탕이 아주 유명해요.", "Sinjuneun ssalguksuwa wanjatangi aju yumyeonghaeyo."),
            },
            {
                "slug": "tainan", "zhWord": "台南", "zhSent": "台南古蹟多，小吃更是美味。",
                "jp": ("台南", "たいなん", "Tainan", "台南は歴史ある街で、グルメも最高です。", "たいなんはれきしあるまちで、ぐるめもさいこうです。", "Tainan wa rekishi aru machi de, gurume mo saikou desu."),
                "kr": ("타이난", "Tainan", "타이난은 유적지도 많고 음식도 정말 맛있어요.", "Tainaneun yujeokjido manko eumsikdo jeongmal masisseoyo."),
            },
            {
                "slug": "gangshan", "zhWord": "岡山", "zhSent": "岡山的羊肉爐暖心又美味。",
                "jp": ("岡山", "おかやま", "Okayama (Gangshan)", "岡山の羊肉鍋は体がぽかぽか温まります。", "おかやまのひつじにくなべはからだがぽかぽかあたたまります。", "Okayama no hitsujiniku nabe wa karada ga pokapoka atatamarimasu."),
                "kr": ("강산", "Gangsan", "강산의 양고기 전골은 몸을 따뜻하게 해 줘요.", "Gangsanui yanggogi jeongoreun momeul ttatteuthage hae jwoyo."),
            },
            {
                "slug": "taipei", "zhWord": "台北", "zhSent": "台北一零一大樓好壯觀。",
                "jp": ("台北", "たいぺい", "Taipei", "台北101はとても立派で美しいビルです。", "たいぺいいちまるいちはとてもりっぱでうつくしいびるです。", "Taipei Ichi-maru-ichi wa totemo rippa de utsukushii biru desu."),
                "kr": ("타이베이", "Taibei", "타이베이 101 빌딩은 정말 웅장해요.", "Taibei ilgongeil bildingeun jeongmal ungjanghaeyo."),
            },
            {
                "slug": "hualien", "zhWord": "花蓮", "zhSent": "花蓮的山海風景令人心曠神怡。",
                "jp": ("花蓮", "かれん", "Karen", "花蓮の山と海の景色に心が癒されます。", "かれんのやまとうみのけしきにこころがいやされます。", "Karen no yama to umi no keshiki ni kokoro ga iyasaremasu."),
                "kr": ("화롄", "Hwaryen", "화롄의 산과 바다 풍경이 정말 평화로워요.", "Hwaryenui sangwa bada punggyeongi jeongmal pyeonghwarowoyo."),
            },
            {
                "slug": "japan", "zhWord": "日本", "zhSent": "春天去日本賞櫻真浪漫。",
                "jp": ("日本", "にほん", "Nihon", "春に日本で桜を見るのはとても素敵です。", "はるににほんでさくらをみるのはとてもすてきです。", "Haru ni Nihon de sakura o miru no wa totemo suteki desu."),
                "kr": ("일본", "Ilbon", "봄에 일본에서 벚꽃을 보면 정말 예뻐요.", "Bome Ilboneseo beotkkocheul bomyeon jeongmal yeppeoyo."),
            },
            {
                "slug": "korea", "zhWord": "韓國", "zhSent": "秋天去韓國看楓葉好美麗。",
                "jp": ("韓国", "かんこく", "Kankoku", "秋に韓国で紅葉を見るのが楽しみです。", "あきにかんこくでもみじをみるのがたのしみです。", "Aki ni Kankoku de momiji o miru no ga tanoshimi desu."),
                "kr": ("한국", "Hanguk", "가을에 한국의 단풍 구경은 정말 아름다워요.", "Gaeure Hangugui danpung gugyeongeun jeongmal areumdawoyo."),
            },
            {
                "slug": "usa", "zhWord": "美國", "zhSent": "美國的風景既開闊又壯麗。",
                "jp": ("アメリカ", "あめりか", "Amerika", "アメリカの景色は広大でとても迫力があります。", "あめりかのけしきはこうだいでとてもはくりょくがあります。", "Amerika no keshiki wa koudai de totemo hakuryoku ga arimasu."),
                "kr": ("미국", "Miguk", "미국의 풍경은 넓고 아주 웅장해요.", "Migugui punggyeongeun neolgo aju ungjanghaeyo."),
            },
            {
                "slug": "france", "zhWord": "法國", "zhSent": "法國巴黎的艾菲爾鐵塔很夢幻。",
                "jp": ("フランス", "ふらんす", "Furansu", "フランス・パリのエッフェル塔はとても優雅です。", "ふらんすぱりのえっふぇるとうはとてもゆうがです。", "Furansu Pari no Efferu-tou wa totemo yuuga desu."),
                "kr": ("프랑스", "Peurangseu", "프랑스 파리의 에펠탑은 정말 낭만적이에요.", "Peurangseu Pariui Epeltabeun jeongmal nangmanjeogieyo."),
            },
            {
                "slug": "taiwan", "zhWord": "台灣", "zhSent": "台灣是個美麗又溫暖的寶島。",
                "jp": ("台湾", "たいわん", "Taiwan", "台湾は美しくて温かい素敵な島です。", "たいわんはうつくしくてあたたかいすてきなしまです。", "Taiwan wa utsukushikute atatakai suteki na shima desu."),
                "kr": ("대만", "Daeman", "대만은 아름답고 따뜻한 보물섬이에요.", "Daemaneun areumdapgo ttatteuthan bomulseomieyo."),
            },
        ],
    },
    {
        "num": "05",
        "key": "jobs",
        "icon": "👩‍⚕️",
        "zh_title": "各行各業",
        "jp_title": "いろいろな仕事",
        "kr_title": "다양한 직업",
        "items": [
            {
                "slug": "doctor", "zhWord": "醫生", "zhSent": "醫生親切地守護大家的健康。",
                "jp": ("医者", "いしゃ", "isha", "お医者さんは親切にみんなの健康を守ります。", "おいしゃさんはしんせつにみんなのけんこうをまもります。", "Oisha-san wa shinsetsu ni minna no kenkou o mamorimasu."),
                "kr": ("의사", "uisa", "의사 선생님이 친절하게 건강을 지켜 주세요.", "Uisa seonsaengnimi chinjeolhage geongangeul jikyeo juseyo."),
            },
            {
                "slug": "nurse", "zhWord": "護士", "zhSent": "護士溫柔細心地照顧病人。",
                "jp": ("看護師", "かんごし", "kangoshi", "看護師さんは優しく患者さんをケアします。", "かんごしさんはやさしくかんじゃさんをけあします。", "Kangoshi-san wa yasashiku kanja-san o kea shimasu."),
                "kr": ("간호사", "ganhosa", "간호사 선생님은 따뜻하고 세심해요.", "Ganhosa seonsaengnimeun ttatteuthago sesimhaeyo."),
            },
            {
                "slug": "teacher", "zhWord": "老師", "zhSent": "老師用心教導每一位學生。",
                "jp": ("先生", "せんせい", "sensei", "先生は毎日楽しく教えてくれます。", "せんせいはまいにちたのしくおしえてくれます。", "Sensei wa mainichi tanoshiku oshiete kuremasu."),
                "kr": ("선생님", "seonsaengnim", "선생님은 늘 재미있게 가르쳐 주세요.", "Seonsaengnimeun neul jaemiitge gareuchyeo juseyo."),
            },
            {
                "slug": "police", "zhWord": "警察", "zhSent": "警察維護大家的交通安全。",
                "jp": ("警察官", "けいさつかん", "keisatsukan", "警察官は街の安全を守ってくれます。", "けいさつかんはまちのあんぜんをまもってくれます。", "Keisatsukan wa machi no anzen o mamotte kuremasu."),
                "kr": ("경찰", "gyeongchal", "경찰관 덕분에 거리가 아주 안전해요.", "Gyeongchalgwan deokbune georiga aju anjeonhaeyo."),
            },
            {
                "slug": "chef", "zhWord": "廚師", "zhSent": "廚師煮出滿桌幸福的料理。",
                "jp": ("シェフ", "しぇふ", "shefu", "シェフは美味しくて幸せな料理を作ります。", "しぇふはおいしくてしあわせなりょうりをつくります。", "Shefu wa oishikute shiawase na ryouri o tsukurimasu."),
                "kr": ("요리사", "yorisa", "요리사가 정성껏 맛있는 음식을 만들어요.", "Yorisaga jeongseongkkeot masinneun eumsigeul mandeureoyo."),
            },
            {
                "slug": "driver", "zhWord": "司機", "zhSent": "司機平穩地載大家到達目的地。",
                "jp": ("運転手", "うんてんしゅ", "untenshu", "運転手さんは安全に目的地まで運びます。", "うんてんしゅさんはあんぜんにもくてきちまではこびます。", "Untenshu-san wa anzen ni mokutekichi made hakobimasu."),
                "kr": ("운전기사", "unjeongisa", "운전기사님이 안전하게 운전해 주세요.", "Unjeongisanimi anjeonhage unjeonhae juseyo."),
            },
            {
                "slug": "farmer", "zhWord": "農夫", "zhSent": "感謝農夫種出香甜的蔬果。",
                "jp": ("農家", "のうか", "nouka", "農家さんが美味しい野菜を育ててくれます。", "のうかさんがおいしいやさいをそだててくれます。", "Nouka-san ga oishii yasai o sodatete kuremasu."),
                "kr": ("농부", "nongbu", "신선한 채소를 길러 주시는 농부님께 감사해요.", "Sinseonhan chaesoreul gilleo jusineun nongbunimkke gamsahaeyo."),
            },
            {
                "slug": "postman", "zhWord": "郵差", "zhSent": "郵差每天準時送來信件與包裹。",
                "jp": ("郵便配達員", "ゆうびんはいたついん", "yuubin haitatsuin", "郵便配達員さんは毎日手紙を届けてくれます。", "ゆうびんはいたついんさんはまいにちてがみをとどけてくれます。", "Yuubin haitatsuin-san wa mainichi tegami o todokete kuremasu."),
                "kr": ("우체부", "uchebu", "우체부 아저씨가 매일 반가운 편지를 전해 줘요.", "Uchebu ajeossiga maeil bangaun pyeonjireul jeonhae jwoyo."),
            },
            {
                "slug": "barber", "zhWord": "理髮師", "zhSent": "理髮師幫我剪了清爽的新髮型。",
                "jp": ("美容師", "びようし", "biyoushi", "美容師さんが素敵な髪型にしてくれました。", "びようしさんがすてきなかみがたにしてくれました。", "Biyoushi-san ga suteki na kamigata ni shite kuremashita."),
                "kr": ("미용사", "miyongsa", "미용사님이 산뜻한 머리 스타일로 잘라 줬어요.", "Miyongsanim-i santteuthan meori seutairro jalla jwosseoyo."),
            },
            {
                "slug": "firefighter", "zhWord": "消防員", "zhSent": "勇敢的消防員保護大家的家園。",
                "jp": ("消防士", "しょうぼうし", "shouboushi", "勇敢な消防士さんはみんなを助けてくれます。", "ゆうかんなしょうぼうしさんはみんなをたすけてくれます。", "Yuukan na shouboushi-san wa minna o tasukete kuremasu."),
                "kr": ("소방관", "sobanggwan", "용감한 소방관님들이 우리를 지켜 주세요.", "Yonggamhan sobanggwannimdeuri urireul jikyeo juseyo."),
            },
            {
                "slug": "boss", "zhWord": "老闆", "zhSent": "水果攤老闆總是笑臉迎人。",
                "jp": ("店主", "てんしゅ", "tenshu", "果物屋さんの店主はいつも笑顔で親切です。", "くだものやさんのてんしゅはいつもえがおでしんせつです。", "Kudamonoya-san no tenshu wa itsumo egao de shinsetsu desu."),
                "kr": ("사장님", "sajangnim", "과일 가게 사장님은 언제나 환하게 웃어 주세요.", "Gwail gage sajangnimeun eonjena hwanhage useo juseyo."),
            },
            {
                "slug": "engineer", "zhWord": "工程師", "zhSent": "工程師設計出好用的科技產品。",
                "jp": ("エンジニア", "えんじにあ", "enjinia", "エンジニアは便利な技術を生み出します。", "えんじにあはべんりなぎじゅつをうみだします。", "Enjinia wa benri na gijutsu o umidashimasu."),
                "kr": ("엔지니어", "enjinieo", "엔지니어는 생활을 편리하게 만드는 기술을 개발해요.", "Enjinieoneun saenghwareul pyeollihage mandeuneun gisureul gaebalhaeyo."),
            },
        ],
    },
    {
        "num": "06",
        "key": "seafood",
        "icon": "🦐",
        "zh_title": "各式海鮮",
        "jp_title": "おいしい海鮮料理",
        "kr_title": "맛있는 해산물",
        "items": [
            {
                "slug": "shrimp", "zhWord": "蝦子", "zhSent": "這盤川燙白蝦鮮甜彈牙。",
                "jp": ("えび", "えび", "ebi", "このゆでえびはプリプリで甘いです。", "このゆでえびはぷりぷりであまいです。", "Kono yude-ebi wa puripuri de amai desu."),
                "kr": ("새우", "saeu", "이 삶은 새우는 탱글탱글하고 달콤해요.", "I salmeun saeuneun taenggeultaenggeulhago dalkomhaeyo."),
            },
            {
                "slug": "crab", "zhWord": "螃蟹", "zhSent": "清蒸紅蟳肉質飽滿真美味。",
                "jp": ("かに", "かに", "kani", "蒸しガニは身がぎっしりで美味しいです。", "むしがにはみがぎっしりでおいしいです。", "Mushigani wa mi ga gisshiri de oishii desu."),
                "kr": ("게", "ge", "찜 게는 살이 꽉 차서 정말 맛있어요.", "Jjim geneun sari kkwak chaseo jeongmal masisseoyo."),
            },
            {
                "slug": "clam", "zhWord": "蛤蜊", "zhSent": "薑絲蛤蜊湯清甜暖胃。",
                "jp": ("はまぐり", "はまぐり", "hamaguri", "生姜入りの貝スープは体が温まります。", "しょうがいりのかいすーぷはからだがあたたまります。", "Shouga-iri no kai suupu wa karada ga atatamarimasu."),
                "kr": ("조개", "jogae", "생강을 넣은 조개탕은 국물이 아주 시원해요.", "Saenggangeul neoeun jogaetangeun gungmuri aju siwonhaeyo."),
            },
            {
                "slug": "oyster", "zhWord": "蚵仔", "zhSent": "剛煎好的蚵仔煎香脆好吃。",
                "jp": ("かき", "かき", "kaki", "できたての牡蠣オムレツは香ばしくて最高です。", "できたてのかきおむれつはこうばしくてさいこうです。", "Dekitate no kaki omuretsu wa koubashikute saikou desu."),
                "kr": ("굴", "gul", "갓 부친 굴전은 바삭하고 고소해요.", "Gat buchin guljeoneun basakhago gosohaeyo."),
            },
            {
                "slug": "squid", "zhWord": "透抽", "zhSent": "川燙透抽清脆又鮮甜。",
                "jp": ("いか", "いか", "ika", "新鮮ないかはコリコリして甘みがあります。", "しんせんないかはこりこりしてあまみがあります。", "Shinsen na ika wa korikori shite amami ga arimasu."),
                "kr": ("오징어", "ojingeo", "신선한 오징어는 쫄깃쫄깃하고 맛있어요.", "Sinseonhan ojingeoneun jjolgitjjolgithago masisseoyo."),
            },
            {
                "slug": "salmon", "zhWord": "鮭魚", "zhSent": "香煎鮭魚外酥內嫩營養滿分。",
                "jp": ("サーモン", "さーもん", "saamon", "焼いたサーモンは外がカリッと中はふんわりです。", "やいたさーもんはそとがかりっとなかはふんわりです。", "Yaita saamon wa soto ga karitto naka wa funwari desu."),
                "kr": ("연어", "yeoneo", "구운 연어는 겉은 바삭하고 속은 부드러워요.", "Guun yeoneoneun geoteun basakhago sogeun budeureowoyo."),
            },
            {
                "slug": "milkfish", "zhWord": "虱目魚", "zhSent": "台南虱目魚肚粥是人間美味。",
                "jp": ("サバヒー", "さばひー", "sabahii", "台南のサバヒーお粥は忘れられない味です。", "たいなんのさばひーおかゆはわすれられないあじです。", "Tainan no sabahii okayu wa wasurerarenai aji desu."),
                "kr": ("밀크피시", "milkeupisi", "타이난 밀크피시 죽은 정말 별미예요.", "Tainan milkeupisi jugeun jeongmal byeolmiyeyo."),
            },
            {
                "slug": "tilapia", "zhWord": "吳郭魚", "zhSent": "紅燒吳郭魚配白飯最對味。",
                "jp": ("ティラピア", "てぃらぴあ", "tirapia", "甘辛い煮魚は白いご飯によく合います。", "あまからいにざかなはしろいごはんによくあいます。", "Amakarai nizakana wa shiroi gohan ni yoku aimasu."),
                "kr": ("틸라피아", "tillapia", "간장 생선 조림은 따뜻한 밥과 잘 어울려요.", "Ganjang saengseon jorimeun ttatteuthan bapgwa jal eoullyeoyo."),
            },
            {
                "slug": "scallop", "zhWord": "干貝", "zhSent": "香煎大干貝鮮嫩多汁。",
                "jp": ("ほたて", "ほたて", "hotate", "大きなほたてのソテーはジューシーで甘いです。", "おおきなほたてのそてーはじゅーしーであまいです。", "Ookina hotate no sotee wa juushii de amai desu."),
                "kr": ("가리비", "garibi", "노릇하게 구운 가리비는 부드럽고 달콤해요.", "Noreuthage guun garibineun budeureopgo dalkomhaeyo."),
            },
            {
                "slug": "lobster", "zhWord": "龍蝦", "zhSent": "喜慶辦桌的大龍蝦好澎湃。",
                "jp": ("ロブスター", "ろぶすたー", "robusutaa", "お祝いの席のロブスターはとても豪華です。", "おいわいのせきのろぶすたーはとてもごうかです。", "Oiwai no seki no robusutaa wa totemo gouka desu."),
                "kr": ("랍스터", "rapseuteo", "잔칫상의 커다란 랍스터가 정말 푸짐해요.", "Janchissangui keodaran rapseuteoga jeongmal pujimhaeyo."),
            },
            {
                "slug": "eel", "zhWord": "鰻魚", "zhSent": "香噴噴的烤鰻魚飯真補元氣。",
                "jp": ("うなぎ", "うなぎ", "unagi", "香ばしいうな丼を食べると元気が出ます。", "こうばしいうなどんをたべるとげんきがでます。", "Koubashii unadon o taberu to genki ga demasu."),
                "kr": ("장어", "jangeo", "노릇한 장어구이 덮밥을 먹으면 힘이 나요.", "Noreuthan jangeogui deopbabeul meogeumyeon himi nayo."),
            },
            {
                "slug": "kelp", "zhWord": "海帶", "zhSent": "海帶排骨湯清爽又健康。",
                "jp": ("昆布", "こんぶ", "konbu", "昆布と豚スペアリブのスープは体に優しいです。", "こんぶとぶたすぺありぶのすーぷはからだにやさしいです。", "Konbu to buta supearibu no suupu wa karada ni yasashii desu."),
                "kr": ("다시마", "dasima", "다시마 갈비탕은 담백하고 건강에 좋아요.", "Dasima galbitangeun dambaekhago geongange joayo."),
            },
        ],
    },
]

COMMON_CLIPS = {
    "jp": {
        "voice": "ja-JP-NanamiNeural",
        "clips": {
            "praise_1": "せいかい！とてもじょうずです！",
            "praise_2": "すごいですね！そのとおりです！",
            "praise_3": "バッチリです！よくできました！",
            "retry_1": "おしい！もういちどきいてみましょう！",
            "retry_2": "だいじょうぶ、もういっかいやってみましょう！",
        },
    },
    "kr": {
        "voice": "ko-KR-SunHiNeural",
        "clips": {
            "praise_1": "정답이에요! 정말 잘했어요!",
            "praise_2": "와, 대단해요! 맞았어요!",
            "praise_3": "최고예요! 아주 정확해요!",
            "retry_1": "아쉬워요, 다시 한 번 들어 보세요!",
            "retry_2": "괜찮아요, 다시 골라 보세요!",
        },
    },
}


def build_html(lang: str, topic: dict) -> str:
    is_kr = lang == "kr"
    course_name = "輕鬆學韓語" if is_kr else "輕鬆學日語"
    lang_label = "韓語" if is_kr else "日語"
    sub_title = topic["kr_title"] if is_kr else topic["jp_title"]
    unit_id = f"{lang}_card_{topic['num']}_{topic['key']}"
    font_link = (
        "https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@500;700;900&family=Noto+Sans+TC:wght@500;700;900&display=swap"
        if is_kr
        else "https://fonts.googleapis.com/css2?family=M+PLUS+Rounded+1c:wght@500;700;800;900&family=Noto+Sans+TC:wght@500;700;900&display=swap"
    )

    deck_items = []
    for it in topic["items"]:
        slug = it["slug"]
        if is_kr:
            word, romaji, sent, sent_romaji = it["kr"]
            reading, sent_reading = "", ""
        else:
            word, reading, romaji, sent, sent_reading, sent_romaji = it["jp"]
            if reading == word:
                reading = ""
        deck_items.append({
            "slug": slug,
            "word": word,
            "reading": reading,
            "romaji": romaji,
            "sent": sent,
            "sentReading": sent_reading,
            "sentRomaji": sent_romaji,
            "zhWord": it["zhWord"],
            "zhSent": it["zhSent"],
            "img": f"../../Taiwanese/images/{topic['key']}/{slug}.jpg",
            "wordAudio": f"../audio/cards/{topic['key']}/{slug}_word.mp3",
            "sentAudio": f"../audio/cards/{topic['key']}/{slug}_sent.mp3",
        })

    deck_json = json.dumps(
        {
            "lang": lang,
            "unitId": unit_id,
            "title": f"{topic['zh_title']}（{sub_title}）",
            "items": deck_items,
        },
        ensure_ascii=False,
        indent=2,
    )

    return f"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=2.0">
  <title>圖卡 {topic['num']}：{topic['zh_title']}（{sub_title}）｜{course_name}寫真有聲字卡</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="{font_link}" rel="stylesheet">
  <link rel="stylesheet" href="../../assets/lang-cards.css">
</head>
<body data-lang="{lang}">
  <header class="lc-topbar">
    <div class="lc-top-left">
      <a class="lc-chip-btn" href="../index.html">🏠 回{course_name}</a>
      <span class="lc-unit-title">{topic['icon']} 圖卡 {topic['num']}：{topic['zh_title']}（{sub_title}）</span>
    </div>
    <div class="lc-top-right">
      <button type="button" class="lc-chip-btn" id="lcRomajiBtn">拼音：開</button>
      <button type="button" class="lc-chip-btn" id="lcSpeedBtn">⚡ 標準</button>
      <button type="button" class="lc-chip-btn" id="lcAutoBtn">自動唸：開</button>
      <span class="lc-counter" id="lcCounter">1 / 12</span>
    </div>
  </header>

  <main class="lc-stage" id="lcStage"></main>

  <footer class="lc-bottombar">
    <button type="button" class="lc-nav-btn" id="lcPrevBtn">⬅ 上一個</button>
    <div class="lc-dots" id="lcDots" aria-label="頁碼導覽"></div>
    <button type="button" class="lc-nav-btn next" id="lcNextBtn">下一個 ➡</button>
  </footer>

  <script>
    window.LANG_DECK = {deck_json};
  </script>
  <script src="../../assets/lang-cards.js"></script>
</body>
</html>
"""


async def synth_one(sem: asyncio.Semaphore, text: str, voice: str, out_path: Path):
    if out_path.exists() and out_path.stat().st_size > 1000:
        return "skip"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    async with sem:
        for attempt in range(3):
            try:
                comm = edge_tts.Communicate(text, voice)
                await comm.save(str(out_path))
                return "ok"
            except Exception as exc:
                if attempt == 2:
                    raise RuntimeError(f"Failed {out_path}: {exc}") from exc
                await asyncio.sleep(1.5 * (attempt + 1))


async def main():
    # 1. Write all 12 HTML files
    for lang, folder in [("jp", "Japanese"), ("kr", "Korean")]:
        slide_dir = ROOT / folder / "Slide"
        slide_dir.mkdir(parents=True, exist_ok=True)
        for topic in TOPICS:
            out_html = slide_dir / f"{lang}_card_{topic['num']}_{topic['key']}.html"
            out_html.write_text(build_html(lang, topic), encoding="utf-8")
            print(f"Wrote {out_html.relative_to(ROOT)}")

    # 2. Synthesize all MP3 audio clips concurrently (gentle concurrency = 6)
    sem = asyncio.Semaphore(6)
    tasks = []
    for lang, folder in [("jp", "Japanese"), ("kr", "Korean")]:
        voice = COMMON_CLIPS[lang]["voice"]
        base_audio = ROOT / folder / "audio" / "cards"
        for cname, ctext in COMMON_CLIPS[lang]["clips"].items():
            tasks.append(synth_one(sem, ctext, voice, base_audio / "common" / f"{cname}.mp3"))
        for topic in TOPICS:
            tdir = base_audio / topic["key"]
            for it in topic["items"]:
                slug = it["slug"]
                if lang == "kr":
                    word, _, sent, _ = it["kr"]
                else:
                    word, _, _, sent, _, _ = it["jp"]
                tasks.append(synth_one(sem, word, voice, tdir / f"{slug}_word.mp3"))
                tasks.append(synth_one(sem, sent, voice, tdir / f"{slug}_sent.mp3"))

    results = await asyncio.gather(*tasks)
    print(f"Audio done: {results.count('ok')} generated, {results.count('skip')} skipped (total {len(results)})")


if __name__ == "__main__":
    asyncio.run(main())
