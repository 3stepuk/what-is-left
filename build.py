#!/usr/bin/env python3
"""Build "What Is Left" — Nine Days of Discernment.

A private nine-day novena for finding God's will in what is left.
Same look and images as the Rosary novena (../rosary-novena).

Run:  python3 build.py
"""
import base64
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
CSS = open(os.path.join(HERE, "style.css"), encoding="utf-8").read()
FONTS = os.path.join(HERE, "fonts")

EXTRA_CSS = r"""
.loading{color:var(--muted);padding:2rem 0}
.book-card{display:block;border:1px solid var(--line);background:var(--card);border-radius:.5rem;padding:1rem 1.1rem;margin:0 0 .8rem;text-decoration:none}
.book-card:hover{border-color:var(--gold)}
.book-card .d{font:600 .68rem/1.4 Cinzel,Georgia,serif;letter-spacing:.14em;text-transform:uppercase;color:var(--muted);display:flex;justify-content:space-between;gap:.5rem}
.book-card h3{color:var(--gold);font-size:1.08rem;margin:.35rem 0 .2rem}
.book-card p{color:var(--muted);font-size:.9rem;margin:0}
.qbox{border:1px solid var(--gold);border-radius:.5rem;padding:1.05rem 1.1rem;margin:1.2rem 0;background:rgba(197,160,89,.07)}
.qbox .eyebrow{margin:0 0 .4rem}
.qbox p{margin:0;font-size:1.1rem}
.actbox{border:1px solid var(--line);border-radius:.5rem;padding:.95rem 1.05rem;margin:0 0 1.2rem;background:var(--card)}
.actbox .eyebrow{margin:0 0 .35rem}
.actbox p{margin:0}
.fatima-word{border-left:2px solid var(--gold);padding:.2rem 0 .2rem .9rem;margin:1.3rem 0;color:var(--muted);font-style:italic}
.fatima-word .eyebrow{margin:0 0 .3rem;font-style:normal}
.fatima-word p{margin:0}
.donebtn{display:inline-flex;gap:.5rem;align-items:center}
.rule-field{margin:0 0 1.1rem}
.rule-field label{display:block;font:600 .78rem/1.4 Cinzel,Georgia,serif;letter-spacing:.14em;text-transform:uppercase;color:var(--gold);margin:0 0 .35rem}
.rule-field textarea{width:100%;min-height:5rem;background:rgba(0,0,0,.25);border:1px solid var(--line);border-radius:.45rem;color:var(--text);font:1.0625rem/1.6 Lora,Georgia,serif;padding:.75rem .85rem;resize:vertical}
.rule-field textarea:focus{outline:2px solid var(--gold);outline-offset:1px}
.tally-grid{display:grid;gap:.8rem;grid-template-columns:repeat(auto-fit,minmax(12rem,1fr))}
.tally-grid label{font-size:.9rem}
.tally-grid input{width:100%;background:rgba(0,0,0,.25);border:1px solid var(--line);border-radius:.45rem;color:var(--text);font:1rem/1.5 Lora,Georgia,serif;padding:.55rem .7rem}
.tally-grid input:focus{outline:2px solid var(--gold);outline-offset:1px}
.savedstate{font-size:.8rem;color:var(--muted);margin:.5rem 0 0}
"""

DAYS = [
    {
        "n": 1,
        "title": "What wilt thou have me to do?",
        "short": "What wilt thou have me to do?",
        "verse": "Acts 9:6",
        "text": "And he, trembling and astonished, said: Lord, what wilt thou have me to do?",
        "image": "images/mysteries/finding.jpg",
        "alt": "The boy Jesus among the doctors in the Temple.",
        "w": 1600, "h": 1284,
        "credit": {"artist": "Albrecht Dürer", "work": "Christ among the Doctors", "date": "1506", "licence": "Public domain"},
        "reflection": "Saul was on the road with a warrant in his hand, sure of where he was going. Then a light, a voice — and all of it gone. The first prayer of discernment is not a plan. It is a question, asked with a whole life behind it: <em>what wilt thou have me to do?</em> You do not need the answer today. You only need to be willing to ask it.",
        "question": "If the Lord asked you now — what would you want him to ask of you?",
        "act": "Write down one question: the one you would ask him if you could ask only one.",
        "fatima": "At Fatima the Angel asked the children only to pray: <em>Pray, pray very much.</em>",
    },
    {
        "n": 2,
        "title": "Speak, Lord",
        "short": "Speak, Lord, for thy servant heareth",
        "verse": "1 Samuel 3:9–10",
        "text": "And the Lord came, and stood, and he called, as he had called the other times, Samuel, Samuel. And Samuel said: Speak, Lord, for thy servant heareth.",
        "image": "images/mysteries/annunciation.jpg",
        "alt": "The angel Gabriel kneels before Mary, who bows in consent.",
        "w": 1600, "h": 1280,
        "credit": {"artist": "Fra Angelico", "work": "The Annunciation (Prado)", "date": "c. 1425–1428", "licence": "Public domain"},
        "reflection": "Samuel did not yet know the Lord: the voice came three times before he recognised it. He needed Eli — someone older, someone who had been listening longer — to tell him how to answer. Most callings are first heard like that: by night, repeated, half-doubted, with another’s help. The answer is not a plan. It is availability: <em>Speak, Lord; thy servant is listening.</em>",
        "question": "Who has been your Eli — and where have you been half-hearing the same voice for years?",
        "act": "Five minutes in silence. No words — only listen.",
        "fatima": "The Angel’s prayer taught to the children: <em>My God, I believe, I adore, I hope, and I love thee. I ask pardon for those who do not believe, do not adore, do not hope, and do not love thee.</em>",
    },
    {
        "n": 3,
        "title": "Teach me to do thy will",
        "short": "Teach me to do thy will",
        "verse": "Psalm 142:10",
        "text": "Teach me to do thy will, for thou art my God: thy good spirit shall lead me into the right land.",
        "image": "images/mysteries/agony.jpg",
        "alt": "Christ prays in the garden while the disciples sleep.",
        "w": 1600, "h": 1600,
        "credit": {"artist": "Andrea Mantegna", "work": "The Agony in the Garden", "date": "1455–56", "licence": "Public domain"},
        "reflection": "Nobody is born knowing how to do God’s will. It is taught — as slowly as any craft — by trying, failing, being corrected, trying again. The psalm does not ask to know the future: it asks for a lesson. <em>Teach me to do thy will</em> is a prayer for today’s obedience, not next year’s plan. In the garden he prayed the same prayer, with sweat like blood: <em>not my will, but thine.</em>",
        "question": "Where does my obedience begin? What is the next small thing I know to do?",
        "act": "Do the one thing you have been putting off — as an offering.",
        "fatima": "At Cana, Our Lady says only: <em>Whatsoever he shall say to you, do ye.</em>",
    },
    {
        "n": 4,
        "title": "By their fruits",
        "short": "By their fruits you shall know them",
        "verse": "Matthew 7:16–17",
        "text": "By their fruits you shall know them. Do men gather grapes of thorns, or figs of thistles? Even so every good tree bringeth forth good fruit, and the evil tree bringeth forth evil fruit.",
        "image": "images/mysteries/visitation.jpg",
        "alt": "Mary greets Elizabeth; the two women embrace.",
        "w": 1600, "h": 1645,
        "credit": {"artist": "Domenico Ghirlandaio", "work": "The Visitation (Louvre)", "date": "1491", "licence": "Public domain"},
        "reflection": "You do not have to settle big questions in the dark. The Gospel gives a test anyone can use: look at the fruit. What has life in it — peace, gratitude, a love that is patient? What drains, agitates, leaves you smaller? Consolation and desolation are not feelings to be trusted blindly; they are weather signs. Ignatius judged by them — and said: <em>in desolation, do not change anything.</em>",
        "question": "What has brought life in me this last year — and what has been draining it?",
        "act": "Write two short lists: life, and drain. No conclusions yet.",
        "fatima": "At Fatima the children offered everything — <em>for the conversion of sinners and in reparation.</em>",
    },
    {
        "n": 5,
        "title": "What hast thou received?",
        "short": "What hast thou that thou hast not received?",
        "verse": "1 Corinthians 4:7",
        "text": "For what hast thou that thou hast not received? And if thou hast received, why dost thou glory, as if thou hadst not received it?",
        "image": "images/mysteries/institution.jpg",
        "alt": "Christ gives his body and blood at the Last Supper.",
        "w": 1600, "h": 1121,
        "credit": {"artist": "Juan de Juanes", "work": "The Last Supper", "date": "c. 1562", "licence": "Public domain"},
        "reflection": "The freedom that makes discernment possible is the discovery that nothing is yours. Paul’s question takes the ground from under pride in one stroke: your mind, your health, your years, your faith — all received. And once you have received them, you can give them back. The prayer that follows is Ignatius’s: <em>Take, O Lord, and receive — my liberty, my memory, my understanding, my whole will.</em>",
        "question": "What have I received that I have been holding as if I made it?",
        "act": "Name five gifts. Then name one you could give away.",
        "fatima": "The Angel taught the children to offer <em>the most precious Body, Blood, Soul and Divinity of Jesus Christ</em> — all that is received, given back.",
    },
    {
        "n": 6,
        "title": "Help my unbelief",
        "short": "I do believe, Lord: help my unbelief",
        "verse": "Mark 9:23",
        "text": "And immediately the father of the boy crying out, with tears said: I do believe, Lord. Help my unbelief.",
        "image": "images/mysteries/carrying.jpg",
        "alt": "Christ carries the cross.",
        "w": 1600, "h": 2499,
        "credit": {"artist": "El Greco", "work": "Christ Carrying the Cross", "date": "1590–95", "licence": "Public domain"},
        "reflection": "The father’s cry is the honest prayer of anyone who has lived long enough to know their own heart. He does not hide the doubt; he brings it with the faith. God can work with honesty; he cannot work with a performance. Say it as it is.",
        "question": "What is the fear underneath the question I have been afraid to ask?",
        "act": "Say it plainly once today — to God, or to one person you trust.",
        "fatima": "<em>O my Jesus, forgive us our sins, save us from the fires of hell; lead all souls to Heaven, especially those most in need of thy mercy.</em>",
    },
    {
        "n": 7,
        "title": "Make me know my end",
        "short": "Make me know my end",
        "verse": "Psalm 38:5",
        "text": "I spoke with my tongue: O Lord, make me know my end. And what is the number of my days: that I may know what is wanting to me.",
        "image": "images/mysteries/presentation.jpg",
        "alt": "Simeon holds the infant Christ in the Temple.",
        "w": 1600, "h": 1265,
        "credit": {"artist": "Andrea Mantegna", "work": "The Presentation", "date": "c. 1454", "licence": "Public domain"},
        "reflection": "The psalmist asks one thing: the number of his days. Not out of morbidity, but the opposite — <em>that I may know what is wanting to me.</em> The old prayer-book counts our years as threescore and ten; whatever the number, the point is to hold it in the hand, awake. What is wanting to you is the question the second half of life is made for.",
        "question": "If twenty years is the number — what is wanting to me?",
        "act": "Make the tally: time · health · gifts · people. Not a plan; an inventory.",
        "fatima": "The seers were children; Francisco and Jacinta died young. Our Lady promised no length of days — only that <em>my Immaculate Heart will triumph.</em>",
    },
    {
        "n": 8,
        "title": "Follow thou me",
        "short": "Feed my lambs … follow thou me",
        "verse": "John 21:15, 19",
        "text": "Jesus saith to Simon Peter: Simon, son of John, lovest thou me more than these? He saith to him: Yea, Lord, thou knowest that I love thee. He saith to him: Feed my lambs. … And when he had said this, he saith to him: Follow me.",
        "image": "images/mysteries/ascension.jpg",
        "alt": "Christ ascends, blessing the disciples.",
        "w": 1600, "h": 2400,
        "credit": {"artist": "Rembrandt van Rijn", "work": "The Ascension", "date": "1636", "licence": "Public domain"},
        "reflection": "Peter had failed, and was asked three times; then he was given work — not a punishment, a charge. What is left is not for keeping: it is for handing on. <em>Lovest thou me</em> comes before <em>feed my lambs</em>. Love is the only ground on which any of the rest of the work makes sense.",
        "question": "Who are the lambs I am asked to feed now — and who has fed me?",
        "act": "Do one thing today for someone younger in the faith — or one who has no one.",
        "fatima": "Our Lady’s first request at Fatima was not for the world but for the children: <em>Pray, pray very much, and make sacrifices for sinners.</em>",
    },
    {
        "n": 9,
        "title": "Behold the handmaid",
        "short": "Behold the handmaid of the Lord",
        "verse": "Luke 1:38",
        "text": "And Mary said: Behold the handmaid of the Lord: be it done to me according to thy word. And the angel departed from her.",
        "image": "images/mysteries/coronation.jpg",
        "alt": "Mary is crowned Queen of Heaven.",
        "w": 1600, "h": 2181,
        "credit": {"artist": "Diego Velázquez", "work": "The Coronation of the Virgin", "date": "1635–36", "licence": "Public domain"},
        "reflection": "The whole of the Christian life is in this sentence: listening, consent, and the word spoken as God’s, not hers. Mary’s <em>yes</em> was not a plan for her whole life — it was the answer to the angel’s word for this moment. That is the rule for what is left: not to know the end, but to answer daily. Now write the rule.",
        "question": "What am I saying yes to — what is my rule for what is left?",
        "act": "Write your Rule: I will… · I will not… · I will give…",
        "fatima": "Our Lady at Fatima: <em>I want to establish in the world devotion to my Immaculate Heart.</em>",
    },
]

DAILY_PRAYER = [
    "If thou art there, this is offered to thee: what is left of my life, in my hands — a few years, a little strength, some faith.",
    "If thou art there, what else would be worth doing but thy will? Show me what thou wouldst have me do with what remains.",
    "Make me ready to let go of what is past, willing to begin again, and glad to be led. Through Christ our Lord. Amen.",
]

PRAYERS = [
    {"title": "The Angel’s Prayer", "sub": "taught to the children at Fatima", "text": [
        "My God, I believe, I adore, I hope, and I love thee. I ask pardon for those who do not believe, do not adore, do not hope, and do not love thee."]},
    {"title": "The Angel’s Prayer of Reparation", "text": [
        "Most Holy Trinity — Father, Son, and Holy Ghost — I adore thee profoundly. I offer thee the most precious Body, Blood, Soul and Divinity of Jesus Christ, present in all the tabernacles of the world, in reparation for the outrages, sacrileges and indifferences by which he is offended. By the infinite merits of the Sacred Heart of Jesus and the intercession of the Immaculate Heart of Mary, I beg the conversion of poor sinners."]},
    {"title": "The Sacrifice Prayer", "text": [
        "O Jesus, this is for love of thee, and for the conversion of sinners, and in reparation for the offences committed against the Immaculate Heart of Mary."]},
    {"title": "The Fatima Prayer", "text": [
        "O my Jesus, forgive us our sins, save us from the fires of hell; lead all souls to Heaven, especially those most in need of thy mercy."]},
    {"title": "The Fatima Novena Prayer", "text": [
        "My dearest Mother Mary, behold me, your child, in prayer at your feet. Accept this Holy Rosary, which I offer you in accordance with your requests at Fatima, as a proof of my tender love for you, for the intentions of the Sacred Heart of Jesus, in atonement for the offenses committed against your Immaculate Heart, and for this special favour which I earnestly request in my Rosary Novena. (Here name your request.)",
        "I beg you to present my petition to your Divine Son. If you will pray for me, I cannot be refused. I know, dearest Mother, that you want me to seek God’s holy Will concerning my request. If what I ask for should not be granted, pray that I may receive that which will be of greater benefit to my soul.",
        "I offer you this Spiritual Bouquet of Roses because I love you. I put all my confidence in you, since your prayers before God are most powerful. For the greater glory of God and for the sake of Jesus, your loving Son, hear and grant my petition. Sweet Heart of Mary, be my salvation. Amen."]},
    {"title": "The Suscipe (St Ignatius)", "text": [
        "Take, O Lord, and receive all my liberty, my memory, my understanding, and my whole will. All that I have and all that I possess thou hast given me: I give it all back to thee, and surrender it wholly to be governed by thy will. Give me love of thyself and thy grace, for this is enough for me."]},
    {"title": "The Our Father", "text": [
        "Our Father, who art in heaven, hallowed be thy name; thy kingdom come; thy will be done on earth as it is in heaven. Give us this day our daily bread; and forgive us our trespasses as we forgive those who trespass against us; and lead us not into temptation, but deliver us from evil. Amen."]},
    {"title": "The Hail Mary", "text": [
        "Hail Mary, full of grace, the Lord is with thee; blessed art thou among women, and blessed is the fruit of thy womb, Jesus. Holy Mary, Mother of God, pray for us sinners, now and at the hour of our death. Amen."]},
    {"title": "The Glory Be", "text": [
        "Glory be to the Father, and to the Son, and to the Holy Ghost; as it was in the beginning, is now, and ever shall be, world without end. Amen."]},
]

ROSARY = {
    "sign": ("The Sign of the Cross",
             ["In the name of the Father, and of the Son, and of the Holy Spirit. Amen."]),
    "creed": ("The Apostles\u2019 Creed", [
        "I believe in God, the Father almighty, Creator of heaven and earth, and in Jesus Christ, his only Son, our Lord, who was conceived by the Holy Spirit, born of the Virgin Mary, suffered under Pontius Pilate, was crucified, died, and was buried; he descended into hell; on the third day he rose again from the dead; he ascended into heaven, and is seated at the right hand of God the Father almighty; from there he will come to judge the living and the dead. I believe in the Holy Spirit, the holy catholic Church, the communion of saints, the forgiveness of sins, the resurrection of the body, and life everlasting. Amen."]),
    "our_father": ("The Our Father", [
        "Our Father, who art in heaven, hallowed be thy name; thy kingdom come; thy will be done on earth as it is in heaven. Give us this day our daily bread; and forgive us our trespasses as we forgive those who trespass against us; and lead us not into temptation, but deliver us from evil. Amen."]),
    "hail_mary": ("The Hail Mary", [
        "Hail Mary, full of grace, the Lord is with thee; blessed art thou among women, and blessed is the fruit of thy womb, Jesus. Holy Mary, Mother of God, pray for us sinners, now and at the hour of our death. Amen."]),
    "glory_be": ("The Glory Be", [
        "Glory be to the Father, and to the Son, and to the Holy Spirit; as it was in the beginning, is now, and ever shall be, world without end. Amen."]),
    "fatima": ("The Fatima Prayer", [
        "O my Jesus, forgive us our sins, save us from the fires of hell; lead all souls to Heaven, especially those most in need of thy mercy. Amen."]),
    "hail_holy_queen": ("The Hail Holy Queen", [
        "Hail, Holy Queen, Mother of Mercy, our life, our sweetness, and our hope. To thee do we cry, poor banished children of Eve. To thee do we send up our sighs, mourning and weeping in this valley of tears. Turn then, most gracious advocate, thine eyes of mercy toward us, and after this our exile, show unto us the blessed fruit of thy womb, Jesus. O clement, O loving, O sweet Virgin Mary.",
        "V. Pray for us, O holy Mother of God.  R. That we may be made worthy of the promises of Christ."]),
    "collect": ("The Closing Prayer", [
        "Let us pray. O God, whose only-begotten Son, by his life, death, and resurrection, has purchased for us the rewards of eternal life; grant, we beseech thee, that, meditating upon these mysteries of the Most Holy Rosary of the Blessed Virgin Mary, we may imitate what they contain and obtain what they promise, through the same Christ our Lord. Amen."]),
}

MYST_SRC = os.path.join(os.path.dirname(HERE), "rosary-mysteries", "data", "mysteries.json")


def load_sets():
    with open(MYST_SRC, encoding="utf-8") as f:
        data = json.load(f)
    return {s["key"]: s for s in data["sets"]}

FONTS_CSS = """
@font-face{font-family:'Cinzel';font-style:normal;font-weight:400;font-display:swap;src:url(data:font/woff2;base64,__B64__) format('woff2')}
@font-face{font-family:'Cinzel';font-style:normal;font-weight:600;font-display:swap;src:url(data:font/woff2;base64,__B64__) format('woff2')}
@font-face{font-family:'Lora';font-style:italic;font-weight:400;font-display:swap;src:url(data:font/woff2;base64,__B64__) format('woff2')}
@font-face{font-family:'Lora';font-style:normal;font-weight:400;font-display:swap;src:url(data:font/woff2;base64,__B64__) format('woff2')}
@font-face{font-family:'Lora';font-style:normal;font-weight:600;font-display:swap;src:url(data:font/woff2;base64,__B64__) format('woff2')}
"""
FONT_FILES = ["cinzel-400.woff2", "cinzel-600.woff2", "lora-400-italic.woff2", "lora-400.woff2", "lora-600.woff2"]


def fonts_css():
    out = FONTS_CSS
    for fn in FONT_FILES:
        with open(os.path.join(FONTS, fn), "rb") as f:
            b64 = base64.b64encode(f.read()).decode("ascii")
        out = out.replace("__B64__", b64, 1)
    return out


JS = r"""
(function () {
  var DATA = __DATA__;
  var DAYS = DATA.days;
  var PRAYERS = DATA.prayers;
  var DAILY = DATA.daily;
  var SETS = DATA.sets, R = DATA.rosary;
  var K_DONE = 'whatisleft-done', K_NOTES = 'whatisleft-notes', K_RULE = 'whatisleft-rule', K_TALLY = 'whatisleft-tally';
  var K_CYCLE = 'whatisleft-cycle', K_DECADES = 'whatisleft-decades';
  var view = document.getElementById('view');
  var MAP15 = { 0: 'glorious', 1: 'joyful', 2: 'sorrowful', 3: 'glorious', 4: 'joyful', 5: 'sorrowful', 6: 'glorious' };
  var MAP20 = { 0: 'glorious', 1: 'joyful', 2: 'sorrowful', 3: 'glorious', 4: 'luminous', 5: 'sorrowful', 6: 'glorious' };
  var WEEKDAYS = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'];

  function esc(s) { return String(s == null ? '' : s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;').replace(/'/g, '&#39;'); }
  function lsGet(k, f) { try { var v = localStorage.getItem(k); return v === null ? f : JSON.parse(v); } catch (e) { return f; } }
  function lsSet(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} }
  function getDone() { var d = lsGet(K_DONE, []); return Array.isArray(d) ? d : []; }
  function setDone(d) { lsSet(K_DONE, d); }
  function getNotes() { var n = lsGet(K_NOTES, {}); return (n && typeof n === 'object') ? n : {}; }
  function setNotes(n) { lsSet(K_NOTES, n); }
  function getRule() { var r = lsGet(K_RULE, {}); return (r && typeof r === 'object') ? r : {}; }
  function setRule(r) { lsSet(K_RULE, r); }
  function getTally() { var t = lsGet(K_TALLY, {}); return (t && typeof t === 'object') ? t : {}; }
  function setTally(t) { lsSet(K_TALLY, t); }
  function getCycle() { return lsGet(K_CYCLE, '15') === '20' ? '20' : '15'; }
  function setCycle(m) { lsSet(K_CYCLE, m); }
  function getDecades() { var d = parseInt(lsGet(K_DECADES, 1), 10); return (d === 1 || d === 2 || d === 5) ? d : 1; }
  function setDecades(d) { lsSet(K_DECADES, d); }
  function setForToday() {
    var map = getCycle() === '20' ? MAP20 : MAP15;
    var d = new Date();
    return { key: map[d.getDay()], weekday: WEEKDAYS[d.getDay()] };
  }
  function todayStr() { var d = new Date(); return d.getDate() + ' ' + d.toLocaleString('en-GB', {month:'long'}) + ' ' + d.getFullYear(); }

  function topbar(cur) {
    function a(href, label, id) { return '<a href="' + href + '"' + (cur === id ? ' aria-current="page"' : '') + '>' + label + '</a>'; }
    return '<div class="top"><a href="#home">' + (cur === 'day' ? '&#8592; The Nine Days' : 'The Nine Days') + '</a><span class="links">' +
      a('#prayers', 'Prayers', 'prayers') + a('#rule', 'The Rule', 'rule') + a('#reflections', 'Reflections', 'reflections') + a('#about', 'About', 'about') + '</span></div>';
  }

  function dailyPrayerHTML() {
    return '<section class="daily-prayer" aria-labelledby="dp"><p class="eyebrow" id="dp">The Daily Prayer</p>' +
      DAILY.map(function (t) { return '<p>' + esc(t) + '</p>'; }).join('') +
      '<p class="note">Prayed on each of the nine days.</p></section>';
  }

  function downloadText(name, text) {
    var blob = new Blob([text], {type: 'text/plain;charset=utf-8'});
    var a = document.createElement('a');
    a.href = URL.createObjectURL(blob); a.download = name;
    document.body.appendChild(a); a.click();
    setTimeout(function () { URL.revokeObjectURL(a.href); a.remove(); }, 600);
  }

  // ---------- HOME ----------
  function renderHome() {
    var done = getDone();
    var next = 1; for (var i = 1; i <= 9; i++) { if (done.indexOf(i) === -1) { next = i; break; } }
    var allDone = done.length >= 9;
    var beginLabel = allDone ? 'Begin again — Day 1' : (done.length ? 'Continue — Day ' + next : 'Begin — Day 1');
    var beads = '';
    for (var n = 1; n <= 9; n++) beads += '<a href="#day-' + n + '" class="' + (done.indexOf(n) !== -1 ? 'done' : '') + '" title="Day ' + n + '">' + n + '</a>';
    var progressText = allDone ? 'All nine days marked.' : (done.length ? done.length + ' of 9 days marked.' : 'No days marked yet.');
    var cards = DAYS.map(function (d) {
      return '<a class="day-card' + (done.indexOf(d.n) !== -1 ? ' done' : '') + '" href="#day-' + d.n + '">' +
        '<span class="d"><span>Day ' + d.n + '</span><span class="tick">' + (done.indexOf(d.n) !== -1 ? '&#10003; prayed' : '') + '</span></span>' +
        '<h3>' + esc(d.title) + '</h3><p>' + esc(d.verse) + '</p></a>';
    }).join('');

    view.innerHTML = topbar('home') + `
<section class="hero">
  <p class="eyebrow">A Nine-Day Novena</p>
  <h1>What Is Left</h1>
  <p>Nine days of praying the Rosary &mdash; one decade, or two &mdash; asking what God wants of the years that remain: not a plan for twenty years, but a way of being of value, somewhere, to someone. Begin on any day.</p>
  <div class="actions">
    <a class="btn primary" href="#day-${allDone ? 1 : next}">${beginLabel}</a>
    <a class="btn" href="#rule">The Rule &mdash; Day 9</a>
  </div>
</section>
<figure class="hero-art">
  <div class="stage"><img src="images/madonna-of-the-rosary.jpg" alt="The Madonna of the Rosary: Our Lady enthroned, giving the Rosary to St Dominic, with St Catherine and the people gathered below."></div>
  <figcaption class="credit">Caravaggio, <em>The Madonna of the Rosary</em>, 1607. Public domain.</figcaption>
</figure>
<section id="nine">
  <h2 class="section" style="text-align:center">Your nine days</h2>
  <p class="progress-text">${progressText}</p>
  <nav class="nine" aria-label="The nine days">${beads}</nav>
</section>
<section id="days">
  <h2 class="section">The nine days</h2>
  <div class="grid">${cards}</div>
</section>
<hr class="sep">
<section>
  <h2 class="section">How the novena is prayed</h2>
  <p class="section-sub">A novena is nine days of prayer &mdash; after the nine days the apostles and Our Lady spent together in the upper room before Pentecost. Begin on any day; the nine days run as you pray them.</p>
  <div class="order">
    <h2>Each of the nine days</h2>
    <ol>
      <li><b>The Daily Prayer</b> &mdash; what is left, placed in God&rsquo;s hands.</li>
      <li><b>The day&rsquo;s Scripture</b> &mdash; read it slowly; sit with the question.</li>
      <li><b>The Rosary</b> &mdash; the opening (Sign of the Cross, the Creed, Our Father, three Hail Marys, Glory Be), then <b>one decade, or two</b> &mdash; or all five &mdash; with the mysteries proper to the day.</li>
      <li><b>A word from Fatima</b> &mdash; the Angel&rsquo;s teaching and Our Lady&rsquo;s asks.</li>
      <li><b>A small act</b> &mdash; the prayer done as well as said.</li>
      <li><b>Your reflection</b> &mdash; write what you notice.</li>
      <li><b>On the ninth day</b> &mdash; write the <a href="#rule">Rule for what is left</a>: I will&hellip; &middot; I will not&hellip; &middot; I will give&hellip;</li>
    </ol>
  </div>
  <p class="section-sub"><a href="#about">How it works</a> &middot; <a href="#prayers">All the prayers</a> &middot; <a href="#reflections">Your reflections</a></p>
</section>`;
  }

  // ---------- ROSARY ----------
  function beadsHTML() {
    var out = '';
    for (var i = 1; i <= 10; i++) out += '<button type="button" class="bead" data-bead="' + i + '" aria-label="Hail Mary ' + i + '"></button>';
    return out;
  }

  function mysteryHTML(m, idx, setLabel) {
    var c = m.credit;
    return '<article class="myst">' +
      '<figure class="myst-art"><div class="stage"><img src="' + esc(m.image) + '" alt="' + esc(m.alt || '') + '" width="' + m.dimensions.w + '" height="' + m.dimensions.h + '" loading="lazy"></div>' +
      '<figcaption class="credit">' + esc(c.artist) + ', <em>' + esc(c.work) + '</em>, ' + esc(c.date) + '. ' + esc(c.licence) + '.</figcaption></figure>' +
      '<div class="myst-body">' +
      '<p class="eyebrow">The ' + esc(setLabel) + ' Mysteries &middot; ' + (idx + 1) + ' of 5</p>' +
      '<h3>' + esc(m.title) + '</h3>' +
      '<p class="meta"><span><b>Fruit</b> ' + esc(m.fruit) + '</span><span><b>Scripture</b> ' + esc(m.scripture) + '</span></p>' +
      '<p class="reflection">' + esc(m.reflection) + '</p>' +
      '<details class="scripture-block"><summary>The Scripture <span class="muted">&middot; Douay-Rheims</span></summary><div class="body"><p class="scripture-text">' + esc(m.scripture_text) + '</p></div></details>' +
      '<div class="beads" role="group" aria-label="Ten Hail Marys — tap a bead to count">' + beadsHTML() + '</div>' +
      '<p class="beadnote">Tap a bead for each Hail Mary, holding the mystery in mind.</p>' +
      '</div></article>';
  }

  function rosaryHTML() {
    var s = setForToday();
    var set = SETS[s.key];
    var cycle = getCycle();
    var decades = getDecades();
    var myst = set.mysteries.slice(0, decades).map(function (m, i) { return mysteryHTML(m, i, set.label); }).join('');
    return `
<section id="rosary">
  <h2 class="section">The Rosary</h2>
  <p class="section-sub">The mysteries proper to today (${esc(s.weekday)}): the <b>${esc(set.label)} Mysteries</b>. One decade is enough; two if you can; all five if you are able.</p>
  <div class="seg" role="group" aria-label="How many decades today">
    <button type="button" data-decades="1" class="${decades === 1 ? 'active' : ''}">One decade</button>
    <button type="button" data-decades="2" class="${decades === 2 ? 'active' : ''}">Two</button>
    <button type="button" data-decades="5" class="${decades === 5 ? 'active' : ''}">All five</button>
  </div>
  <div class="cycle-toggle" role="group" aria-label="Mystery cycle">
    <button type="button" data-cycle="15" class="${cycle === '15' ? 'active' : ''}">Traditional (15)</button>
    <button type="button" data-cycle="20" class="${cycle === '20' ? 'active' : ''}">With Luminous (20)</button>
  </div>
  <details><summary>The opening prayers &amp; the Creed</summary><div class="body">
    <p><b>The order.</b> Sign of the Cross &middot; Apostles&rsquo; Creed &middot; Our Father &middot; three Hail Marys (for faith, hope and charity) &middot; Glory Be. Then, for each decade: Our Father &middot; ten Hail Marys &middot; Glory Be &middot; the Fatima Prayer.</p>
    <p><b>The Sign of the Cross.</b> ${esc(R.sign[1][0])}</p>
    <p><b>The Apostles&rsquo; Creed.</b> ${esc(R.creed[1][0])}</p>
    <p><b>Our Father &middot; three Hail Marys &middot; Glory Be.</b> After the Creed, one Our Father, then three Hail Marys &mdash; for faith, hope and charity &mdash; then the Glory Be.</p>
  </div></details>
  <details><summary>The prayers of the decade</summary><div class="body">
    <p><b>The Our Father.</b> ${esc(R.our_father[1][0])}</p>
    <p><b>The Hail Mary.</b> ${esc(R.hail_mary[1][0])}</p>
    <p><b>The Glory Be.</b> ${esc(R.glory_be[1][0])}</p>
    <p><b>The Fatima Prayer.</b> ${esc(R.fatima[1][0])}</p>
  </div></details>
  <div class="mysteries">${myst}</div>
</section>

<div class="closing">
  <p class="eyebrow" style="margin-top:0">To close</p>
  <p><b>The Hail Holy Queen.</b> ${esc(R.hail_holy_queen[1][0])}</p>
  <p>${esc(R.hail_holy_queen[1][1])}</p>
  <p><b>The closing prayer.</b> ${esc(R.collect[1][0])}</p>
  <p class="note">In the name of the Father, and of the Son, and of the Holy Spirit. Amen.</p>
</div>`;
  }

  // ---------- DAY ----------
  function renderDay(n) {
    if (!(n >= 1 && n <= 9)) { renderHome(); return; }
    var d = DAYS[n - 1];
    var done = getDone();
    var isDone = done.indexOf(n) !== -1;
    var notes = getNotes();
    var note = notes[n] || '';
    var prev = n > 1 ? '#day-' + (n - 1) : '#home';
    var next = n < 9 ? '#day-' + (n + 1) : '#home';

    view.innerHTML = topbar('day') + `
<p class="eyebrow">Day ${d.n} of 9</p>
<h1>${esc(d.title)}</h1>
<div class="scripture"><p class="scripture-ref">${esc(d.verse)} <span class="trans">Douay-Rheims</span></p><p class="scripture-text">${esc(d.text)}</p></div>

${dailyPrayerHTML()}

<figure>
  <div class="stage"><img src="${d.image}" alt="${esc(d.alt)}" width="${d.w}" height="${d.h}" loading="lazy"></div>
  <figcaption class="credit">${esc(d.credit.artist)}, <em>${esc(d.credit.work)}</em>, ${esc(d.credit.date)}. ${esc(d.credit.licence)}.</figcaption>
</figure>

<p class="reflection">${d.reflection}</p>

<div class="qbox">
  <p class="eyebrow">Sit with this</p>
  <p>${esc(d.question)}</p>
</div>

<div class="actbox">
  <p class="eyebrow">Today &middot; a small act</p>
  <p>${esc(d.act)}</p>
</div>
${d.n === 9 ? '<div class="actions" style="justify-content:flex-start;margin:0 0 1.2rem"><a class="btn primary" href="#rule">Write your Rule &mdash; I will &middot; I will not &middot; I will give</a></div>' : ''}

<div class="fatima-word">
  <p class="eyebrow">A word from Fatima</p>
  <p>${d.fatima}</p>
</div>

${rosaryHTML()}

<section class="reflect">
  <p class="eyebrow">Your reflection &middot; Day ${d.n}</p>
  <p class="section-sub">Saved on this device as you write. Use <a href="#reflections">Reflections</a> to download all of them.</p>
  <textarea id="note" class="note" data-refday="${d.n}" placeholder="What struck you today&hellip;">${esc(note)}</textarea>
  <p class="savestate" id="saveState"></p>
</section>

<div class="done-row">
  <button type="button" class="btn ${isDone ? '' : 'primary'}" id="doneBtn" data-day="${d.n}">${isDone ? '&#10003; Day marked prayed' : 'Mark this day prayed'}</button>
</div>

<nav class="nav" aria-label="Previous and next day">
  <a href="${prev}"><small>${n > 1 ? 'Previous' : 'The Nine Days'}</small>${n > 1 ? 'Day ' + (n - 1) + ' — ' + esc(DAYS[n - 2].title) : 'Home'}</a>
  <a href="${next}"><small>${n < 9 ? 'Next' : 'The Nine Days'}</small>${n < 9 ? 'Day ' + (n + 1) + ' — ' + esc(DAYS[n].title) : 'Home'}</a>
</nav>`;
  }

  // ---------- RULE ----------
  function renderRule() {
    var r = getRule(); var t = getTally();
    view.innerHTML = topbar('rule') + `
<p class="eyebrow">Day nine &middot; and after</p>
<h1>The Rule for What Is Left</h1>
<p class="section-sub">The close of Day 9 &mdash; and for the days after. Three lines: not a plan for twenty years, a rule for the next day. Written in pencil, lived in hope. Saved in this browser only; download a copy with the button below.</p>

<div class="rule-field"><label for="r-will">I will&hellip;</label><textarea id="r-will" data-rule="will" placeholder="The one thing I will do.">${esc(r.will || '')}</textarea></div>
<div class="rule-field"><label for="r-willnot">I will not&hellip;</label><textarea id="r-willnot" data-rule="willnot" placeholder="What I will stop, or refuse.">${esc(r.willnot || '')}</textarea></div>
<div class="rule-field"><label for="r-give">I will give&hellip;</label><textarea id="r-give" data-rule="give" placeholder="What I will give away.">${esc(r.give || '')}</textarea></div>

<hr class="sep">
<h2 class="section">What is left &mdash; the tally</h2>
<p class="section-sub">Not a plan. An inventory, kept honestly.</p>
<div class="tally-grid">
  <div><label>Time</label><input data-tally="time" value="${esc(t.time || '')}" placeholder="what time remains"></div>
  <div><label>Health &amp; strength</label><input data-tally="health" value="${esc(t.health || '')}" placeholder="honestly"></div>
  <div><label>Gifts</label><input data-tally="gifts" value="${esc(t.gifts || '')}" placeholder="what I can do"></div>
  <div><label>People</label><input data-tally="people" value="${esc(t.people || '')}" placeholder="who is left"></div>
</div>
<p class="savedstate" id="ruleState"></p>
<div class="actions" style="margin-top:1.4rem">
  <button type="button" class="btn primary" id="dlRule">Download my rule</button>
  <button type="button" class="btn" onclick="window.print()">Print</button>
</div>
<p class="note" style="margin-top:1rem">Discernment note: in desolation, make no change. Write the rule in consolation, and test it by its fruit. <a href="#about">More&hellip;</a></p>`;
  }

  // ---------- PRAYERS ----------
  function renderPrayers() {
    var order = `
<div class="order">
<h2>The Rosary &mdash; the order</h2>
<ol>
<li><b>Opening:</b> the Sign of the Cross &middot; the Apostles&rsquo; Creed &middot; Our Father &middot; three Hail Marys (for faith, hope and charity) &middot; Glory Be.</li>
<li><b>Each decade:</b> Our Father &middot; ten Hail Marys &middot; Glory Be &middot; the Fatima Prayer.</li>
<li><b>To close:</b> the Hail Holy Queen &middot; the closing prayer &middot; the Sign of the Cross.</li>
</ol>
<p class="note">The mysteries follow the day of the week: Joyful &mdash; Monday and Saturday &middot; Sorrowful &mdash; Tuesday and Friday &middot; Glorious &mdash; Wednesday and Sunday (with the Luminous, Thursday). One decade is enough; two if you can; all five if you are able.</p>
</div>`;
    view.innerHTML = topbar('prayers') + `
<p class="eyebrow">The Prayers</p>
<h1>The prayers</h1>
<p class="section-sub">The prayers said across the nine days &mdash; the Rosary in its order, the Angel&rsquo;s teaching at Fatima, the Fatima prayers, and the old prayers the Church has always used.</p>
${dailyPrayerHTML()}
${order}
<h2 class="section">The Rosary &mdash; the prayers</h2>
<div class="prayer-block"><h2>The Sign of the Cross</h2><p>${esc(R.sign[1][0])}</p></div>
<div class="prayer-block"><h2>The Apostles&rsquo; Creed</h2><p>${esc(R.creed[1][0])}</p></div>
<div class="prayer-block"><h2>The Our Father</h2><p>${esc(R.our_father[1][0])}</p></div>
<div class="prayer-block"><h2>The Hail Mary</h2><p>${esc(R.hail_mary[1][0])}</p></div>
<div class="prayer-block"><h2>The Glory Be</h2><p>${esc(R.glory_be[1][0])}</p></div>
<div class="prayer-block"><h2>The Fatima Prayer</h2><p>${esc(R.fatima[1][0])}</p></div>
<div class="prayer-block"><h2>The Hail Holy Queen</h2><p>${esc(R.hail_holy_queen[1][0])}</p><p>${esc(R.hail_holy_queen[1][1])}</p></div>
<div class="prayer-block"><h2>The Closing Prayer</h2><p>${esc(R.collect[1][0])}</p></div>
<h2 class="section">The Fatima prayers</h2>
` + PRAYERS.map(function (p) {
      return '<div class="prayer-block"><h2>' + esc(p.title) + '</h2>' +
        (p.sub ? '<p class="note">' + esc(p.sub) + '</p>' : '') +
        p.text.map(function (t) { return '<p>' + esc(t) + '</p>'; }).join('') + '</div>';
    }).join('') + `<p class="note">The Fatima prayers are traditional devotional texts. Scripture quotations are from the Douay-Rheims (Challoner).</p>`;
  }

  // ---------- REFLECTIONS ----------
  function renderReflections() {
    var notes = getNotes();
    var rows = DAYS.map(function (d) {
      var txt = (notes[d.n] || '').trim();
      return '<div class="ref-day"><h3><a href="#day-' + d.n + '">Day ' + d.n + ' &middot; ' + esc(d.title) + '</a></h3>' +
        (txt ? '<p>' + esc(txt).replace(/\n/g, '<br>') + '</p>' : '<p class="muted">Nothing written yet.</p>') + '</div>';
    }).join('');
    view.innerHTML = topbar('reflections') + `
<p class="eyebrow">Your reflections</p>
<h1>Your reflections</h1>
<p class="section-sub">All nine days in one place. Kept in this browser only &mdash; download a copy to keep them safe.</p>
<div class="actions" style="justify-content:flex-start;margin-bottom:1.4rem">
  <button type="button" class="btn primary" id="dlNotes">Download all my reflections</button>
</div>
${rows}`;
  }

  // ---------- ABOUT ----------
  function renderAbout() {
    view.innerHTML = topbar('about') + `
<p class="eyebrow">About</p>
<h1>What this is</h1>
<p class="section-sub">A private nine-day novena of discernment &mdash; for finding God&rsquo;s will in what is left of a life. Made for Mark; not published.</p>

<div class="prayer-block"><h2>What a novena is</h2>
<p>A novena is nine days of prayer &mdash; from the nine days between the Ascension and Pentecost, which the apostles and Our Lady spent together in the upper room. It has no fixed form: nine days of asking, of listening, of coming back the next day.</p>
<p>Begin on any day. The nine days run as you pray them; if you miss a day, take it up again where you left off.</p></div>

<div class="prayer-block"><h2>How to pray these nine days</h2>
<p><b>The Daily Prayer</b> &mdash; said every day. <b>The day&rsquo;s Scripture</b> &mdash; read it aloud, slowly, twice. <b>The question</b> &mdash; do not answer it quickly; carry it through the day. <b>The Rosary</b> &mdash; the opening (Sign of the Cross, Apostles&rsquo; Creed, Our Father, three Hail Marys for faith, hope and charity, Glory Be), then one decade, or two, or all five, with the mysteries proper to the day (Joyful Monday &amp; Saturday &middot; Sorrowful Tuesday &amp; Friday &middot; Glorious Wednesday &amp; Sunday). <b>A word from Fatima</b> &mdash; the Angel&rsquo;s teaching and Our Lady&rsquo;s asks. <b>A small act</b> &mdash; the prayer put into the hands. <b>Your reflection</b> &mdash; one or two honest lines. Then mark the day prayed.</p>
<p>On the ninth day &mdash; after the Rosary, as the last act &mdash; write the <a href="#rule">Rule for what is left</a>: <i>I will&hellip; I will not&hellip; I will give&hellip;</i> It is the close of Day 9 and for the days after; it is always in the top bar.</p>
<p>You need not pray all five decades. <b>One decade is enough; two if you can; all five if you are able.</b> Choose on the day; the beads keep count.</p></div>

<div class="prayer-block"><h2>On discernment</h2>
<p><b>The desire.</b> God&rsquo;s will is usually found in what you most deeply desire &mdash; beneath the surface wants. <i>What are you asking for?</i></p>
<p><b>Consolation and desolation.</b> Ignatius gave a rule: what brings peace, life and courage is of God; what leaves you agitated, drained and smaller is not. <i>In desolation, make no change.</i></p>
<p><b>Freedom.</b> Indifference does not mean not caring. It means being ready to give up even the good for the better. <i>What are you holding so tightly that you cannot hear?</i></p>
<p><b>Fruit.</b> <i>By their fruits you shall know them.</i> Give it time; watch what it produces.</p>
<p><b>Another ear.</b> Samuel needed Eli. Take the hard question to a priest or a wise friend.</p></div>

<div class="prayer-block"><h2>Honest notes</h2>
<p>Scripture: the Douay-Rheims (Challoner) translation. The paintings are public domain, credited with each day. The Fatima prayers are traditional devotional texts. The Daily Prayer was written for this novena &mdash; not a traditional text.</p>
<p>This is a private page for personal prayer &mdash; not an official text, and not a substitute for the counsel of a priest. Reflections and the Rule are kept in this browser only; download them if you want to keep them.</p></div>`;
  }

  // ---------- EVENTS ----------
  view.addEventListener('input', function (e) {
    var el = e.target;
    if (!el) return;
    if (el.id === 'note' && el.getAttribute('data-refday')) {
      var day = el.getAttribute('data-refday');
      var notes = getNotes(); notes[day] = el.value; setNotes(notes);
      var st = document.getElementById('saveState'); if (st) st.textContent = 'Saved on this device.';
    }
  });

  view.addEventListener('input', function (e) {
    var el = e.target;
    if (!el) return;
    if (el.getAttribute && el.getAttribute('data-rule')) {
      var r = getRule(); r[el.getAttribute('data-rule')] = el.value; setRule(r);
      var st = document.getElementById('ruleState'); if (st) st.textContent = 'Saved on this device.';
    }
    if (el.getAttribute && el.getAttribute('data-tally')) {
      var t = getTally(); t[el.getAttribute('data-tally')] = el.value; setTally(t);
      var st2 = document.getElementById('ruleState'); if (st2) st2.textContent = 'Saved on this device.';
    }
  });

  view.addEventListener('click', function (e) {
    var bead = e.target.closest ? e.target.closest('.bead') : null;
    if (bead) {
      var row = bead.parentNode;
      var bn = parseInt(bead.getAttribute('data-bead'), 10);
      var current = 0;
      var beads = row.querySelectorAll('.bead');
      for (var bi = 0; bi < beads.length; bi++) if (beads[bi].classList.contains('on')) current = bi + 1;
      var target = (current === bn) ? 0 : bn;
      for (var bj = 0; bj < beads.length; bj++) beads[bj].classList.toggle('on', bj < target);
      return;
    }
    var cyc = e.target.closest ? e.target.closest('[data-cycle]') : null;
    if (cyc) { setCycle(cyc.getAttribute('data-cycle')); rerenderDayFromHash(); return; }
    var dec = e.target.closest ? e.target.closest('[data-decades]') : null;
    if (dec) { setDecades(parseInt(dec.getAttribute('data-decades'), 10)); rerenderDayFromHash(); return; }
    var el = e.target;
    while (el && el !== view && el.id !== 'doneBtn' && el.id !== 'dlRule' && el.id !== 'dlNotes') el = el.parentNode;
    if (!el || el === view) return;
    if (el.id === 'doneBtn') {
      var day = parseInt(el.getAttribute('data-day'), 10);
      var done = getDone();
      if (done.indexOf(day) === -1) { done.push(day); } else { done = done.filter(function (x) { return x !== day; }); }
      setDone(done);
      renderDay(day);
    }
    if (el.id === 'dlRule') {
      var r = getRule(), t = getTally();
      var out = 'WHAT IS LEFT — the Rule for what is left (' + todayStr() + ')\n\n' +
        'I will…\n' + (r.will || '') + '\n\n' +
        'I will not…\n' + (r.willnot || '') + '\n\n' +
        'I will give…\n' + (r.give || '') + '\n\n' +
        'What is left — the tally\n' +
        'Time: ' + (t.time || '') + '\nHealth: ' + (t.health || '') + '\nGifts: ' + (t.gifts || '') + '\nPeople: ' + (t.people || '') + '\n';
      downloadText('what-is-left—rule.txt', out);
    }
    if (el.id === 'dlNotes') {
      var notes = getNotes(); var out = 'WHAT IS LEFT — my reflections\n\n';
      DAYS.forEach(function (d) { out += 'Day ' + d.n + ' — ' + d.title + ' (' + d.verse + ')\n' + (notes[d.n] || '') + '\n\n'; });
      downloadText('what-is-left—reflections.txt', out);
    }
  });

  document.addEventListener('keydown', function (e) {
    if (e.metaKey || e.ctrlKey || e.altKey) return;
    if (location.hash.indexOf('#day-') !== 0) return;
    var n = parseInt(location.hash.replace(/^#day-/, ''), 10);
    if (!(n >= 1 && n <= 9)) return;
    var t = e.target && e.target.tagName;
    if (t && /^(INPUT|TEXTAREA|SELECT|BUTTON)$/.test(t)) return;
    if (e.key === 'ArrowLeft') { e.preventDefault(); location.hash = n > 1 ? '#day-' + (n - 1) : '#home'; }
    else if (e.key === 'ArrowRight') { e.preventDefault(); location.hash = n < 9 ? '#day-' + (n + 1) : '#home'; }
  });

  function rerenderDayFromHash() {
    var h = (location.hash || '').replace(/^#day-/, '');
    var day = parseInt(h, 10);
    if (day >= 1 && day <= 9 && location.hash.indexOf('#day-') === 0) {
      renderDay(day);
      window.scrollTo(0, 0);
    }
  }

  function route() {
    var h = (location.hash || '#home').replace(/^#/, '');
    if (location.hash.indexOf('#day-') === 0) { renderDay(parseInt(h.slice(4), 10)); window.scrollTo(0, 0); }
    else if (h === 'prayers') { renderPrayers(); }
    else if (h === 'rule') { renderRule(); }
    else if (h === 'reflections') { renderReflections(); }
    else if (h === 'about') { renderAbout(); }
    else { renderHome(); }
  }
  window.addEventListener('hashchange', route);
  route();
})();
"""


def build():
    data = {"days": DAYS, "prayers": PRAYERS, "daily": DAILY_PRAYER,
            "sets": load_sets(), "rosary": ROSARY}
    css = CSS.replace("__FONTS__", fonts_css()) + EXTRA_CSS
    js = JS.replace("__DATA__", json.dumps(data, ensure_ascii=False))
    html = f"""<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="robots" content="noindex,nofollow">
<title>What Is Left &mdash; Nine Days of Discernment</title>
<meta name="description" content="What Is Left — nine days of discernment for the years that remain.">
<meta name="theme-color" content="#11100f">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='12' fill='%2311100f'/%3E%3Ccircle cx='32' cy='32' r='15' fill='none' stroke='%23c5a059' stroke-width='3'/%3E%3Ccircle cx='32' cy='14' r='4' fill='%23c5a059'/%3E%3C/svg%3E">
<style>{css}</style>
</head>
<body>
<div class="wrap">
<main id="view">
<p class="loading">Loading…</p>
</main>
<p class="footer" style="text-align:center">What Is Left &middot; nine days of discernment &middot; For private prayer &middot; Scripture: Douay-Rheims &middot; Art: public domain, credited on each day</p>
</div>
<script>{js}</script>
</body>
</html>
"""
    out = os.path.join(HERE, "index.html")
    with open(out, "w", encoding="utf-8") as f:
        f.write(html)
    return out, len(html)


if __name__ == "__main__":
    p, n = build()
    print(f"wrote {p} ({n/1024:.1f} KB)")
