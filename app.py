from flask import Flask, render_template_string

app = Flask(__name__)

HTML = """
<!DOCTYPE html>  
<html lang="en">  
<head>  
<meta charset="UTF-8">  
<meta name="viewport" content="width=device-width, initial-scale=1.0">  
<title>MR TUFAJJOL | CapCut Master Creator</title>  
<style>  
*{ margin:0; padding:0; box-sizing:border-box; scroll-behavior:smooth; }  
body{ font-family:Arial, sans-serif; background:#080808; color:#fff; line-height:1.6; }  
header{ position:fixed; width:100%; top:0; z-index:1000; padding:18px 7%; display:flex; justify-content:space-between; align-items:center; background:rgba(0,0,0,.75); backdrop-filter:blur(12px); border-bottom:1px solid #222; }  
.logo{ font-size:25px; font-weight:bold; color:#00f2ea; }  
nav a{ color:#fff; text-decoration:none; margin-left:25px; transition:.3s; }  
nav a:hover{ color:#00f2ea; }  
.hero{ min-height:100vh; display:flex; justify-content:center; align-items:center; text-align:center; padding:120px 20px 60px; background: radial-gradient(circle at 20% 20%,#00f2ea22,transparent 30%), radial-gradient(circle at 80% 80%,#ff005522,transparent 30%), #080808; }  
.hero-content{ max-width:900px; }  
.badge{ display:inline-block; padding:8px 18px; border:1px solid #00f2ea; border-radius:30px; color:#00f2ea; margin-bottom:20px; }  
.hero h1{ font-size:65px; line-height:1.1; margin-bottom:20px; }  
.gradient{ background:linear-gradient(90deg,#00f2ea,#ff0055); -webkit-background-clip:text; color:transparent; }  
.hero p{ max-width:700px; margin:auto; color:#bbb; font-size:19px; }  
.buttons{ margin-top:30px; }  
.btn{ display:inline-block; padding:13px 25px; margin:7px; border-radius:30px; text-decoration:none; font-weight:bold; background:#00f2ea; color:#000; transition:.3s; }  
.btn:hover{ transform:translateY(-3px); box-shadow:0 0 25px #00f2ea66; }  
.btn.dark{ background:#222; color:#fff; border:1px solid #444; }  
section{ padding:100px 7%; }  
.title{ text-align:center; margin-bottom:50px; }  
.title h2{ font-size:42px; }  
.title p{ color:#999; }  
.about{ max-width:900px; margin:auto; text-align:center; color:#bbb; font-size:18px; }  
.info{ margin-top:30px; display:flex; justify-content:center; gap:20px; flex-wrap:wrap; }  
.info-box{ background:#111; border:1px solid #222; padding:20px 30px; border-radius:15px; }  
.skills{ display:grid; grid-template-columns:repeat(auto-fit,minmax(220px,1fr)); gap:20px; }  
.skill{ background:#111; padding:30px; border-radius:18px; border:1px solid #222; transition:.3s; }  
.skill:hover{ transform:translateY(-7px); border-color:#00f2ea; }  
.skill h3{ margin-bottom:10px; color:#00f2ea; }  
.skill p{ color:#aaa; }  
.projects{ display:grid; grid-template-columns:repeat(auto-fit,minmax(260px,1fr)); gap:25px; }  
.project{ background:#111; padding:30px; border-radius:20px; border:1px solid #222; }  
.project h3{ margin-bottom:12px; color:#fff; }  
.project p{ color:#aaa; }  
.project span{ display:inline-block; margin-top:20px; color:#00f2ea; }  
.gallery{ display:grid; grid-template-columns:repeat(auto-fit,minmax(220px,1fr)); gap:15px; }  
.gallery div{ height:230px; border-radius:18px; background: linear-gradient(135deg,#00f2ea22,#ff005522), #151515; display:flex; justify-content:center; align-items:center; text-align:center; color:#777; border:1px solid #222; }  
.contact{ text-align:center; background:#0d0d0d; }  
.contact p{ color:#aaa; margin:10px; }  
.social{ margin-top:25px; }  
.social a{ display:inline-block; margin:7px; padding:11px 20px; border-radius:25px; background:#151515; border:1px solid #333; color:#fff; text-decoration:none; }  
.social a:hover{ border-color:#00f2ea; color:#00f2ea; }  
footer{ text-align:center; padding:30px; background:#050505; color:#777; }  
@media(max-width:700px){  
    header{ padding:15px 5%; }  
    nav{ display:none; }  
    .hero h1{ font-size:42px; }  
    .hero p{ font-size:16px; }  
    section{ padding:75px 5%; }  
    .title h2{ font-size:32px; }  
}  
</style>  
</head>  
<body>  
<header>  
<div class="logo">MR TUFAJJOL</div>  
<nav>  
<a href="#home">Home</a>  
<a href="#about">About</a>  
<a href="#skills">Skills</a>  
<a href="#projects">Projects</a>  
<a href="#gallery">Gallery</a>  
<a href="#contact">Contact</a>  
</nav>  
</header>  

<section class="hero" id="home">  
<div class="hero-content">  
<div class="badge">CAPCUT MASTER CREATOR • LEVEL 7</div>  
<h1>Hi, I'm <span class="gradient">MR TUFAJJOL</span></h1>  
<h2>Digital Content Creator & Visual Artist</h2>  
<p>Passionate about CapCut templates, video editing, AI-powered creativity, digital art and visual storytelling. Creating digital experiences from Sylhet, Bangladesh.</p>  
<div class="buttons">  
<a class="btn" href="#projects">Explore My Work</a>  
<a class="btn dark" href="#contact">Connect With Me</a>  
</div>  
</div>  
</section>  

<section id="about">  
<div class="title">  
<h2>About Me</h2>  
<p>Who is MR TUFAJJOL?</p>  
</div>  
<div class="about">  
<p>I am <b>Md Tufajjol Ahmed Dalim</b>, professionally known as <b>MR TUFAJJOL</b> — a passionate student, Level 7 CapCut Master Creator and digital content creator from Balaganj, Sylhet, Bangladesh.</p>  
<p style="margin-top:20px;">I am dedicated to creating engaging video templates, high-quality visual art and exploring innovative digital tools that combine creativity with technology.</p>  
<div class="info">  
<div class="info-box">📍 Sylhet, Bangladesh</div>  
<div class="info-box">🎬 CapCut Master Creator</div>  
<div class="info-box">🎨 Digital Creator</div>  
</div>  
</div>  
</section>  

<section id="skills">  
<div class="title">  
<h2>Core Skills</h2>  
<p>What I love creating</p>  
</div>  
<div class="skills">  
<div class="skill">  
<h3>🎬 Video Production</h3>  
<p>CapCut Template Design, Visual Storytelling, Effects, Transitions and creative video editing.</p>  
</div>  
<div class="skill">  
<h3>🤖 AI & Creative Tech</h3>  
<p>Prompt Engineering, AI Visual Creation, Character Consistency and Digital Art Generation.</p>  
</div>  
<div class="skill">  
<h3>📱 Mobile & Tech</h3>  
<p>Digital workflows, iOS management, mobile optimization and gaming.</p>  
</div>  
<div class="skill">  
<h3>📸 Photography</h3>  
<p>Portrait Photography, Nature & Landscape Photography and Cultural Event Styling.</p>  
</div>  
</div>  
</section>  

<section id="projects">  
<div class="title">  
<h2>Featured Projects</h2>  
<p>My creative work</p>  
</div>  
<div class="projects">  
<div class="project">  
<h3>🚀 CapCut Creator Hub</h3>  
<p>Creating trending CapCut video templates designed for creators around the world.</p>  
<span>CapCut Creator</span>  
</div>  
<div class="project">  
<h3>🤖 AI Visual Portfolio</h3>  
<p>Creating customized AI-generated portraits and visual artwork with consistent creative aesthetics.</p>  
<span>AI Creative Technology</span>  
</div>  
<div class="project">  
<h3>📷 Photography Gallery</h3>  
<p>Capturing rural landscapes, riverbanks and traditional cultural celebrations across Bangladesh.</p>  
<span>Photography</span>  
</div>  
<div class="project">  
<h3>🎮 Mobile Gaming</h3>  
<p>Exploring mobile gaming and digital optimization including Free Fire and MadOut2.</p>  
<span>Gaming & Technology</span>  
</div>  
</div>  
</section>  

<section id="gallery">  
<div class="title">  
<h2>Visual Gallery</h2>  
<p>Creative moments & digital art</p>  
</div>  
<div class="gallery">  
<div>📸<br>Photography</div>  
<div>🎨<br>AI Digital Art</div>  
<div>🎬<br>Video Editing</div>  
<div>🌄<br>Nature & Landscape</div>  
<div>💍<br>Cultural Events</div>  
<div>✨<br>Creative Visuals</div>  
</div>  
</section>  

<section class="contact" id="contact">  
<div class="title">  
<h2>Let's Connect</h2>  
<p>Follow MR TUFAJJOL online</p>  
</div>  
<p><b>Alias:</b> MR TUFAJJOL</p>  
<p><b>Location:</b> Sylhet, Bangladesh</p>  
<div class="social">  
<a href="https://www.tiktok.com/@mr_tufajjol" target="_blank">TikTok</a>  
<a href="https://youtube.com/@mrtufajjol" target="_blank">YouTube</a>  
<a href="https://www.facebook.com/mdtufajjolahmed0" target="_blank">Facebook</a>  
<a href="https://mobile.capcutshare.com/s/Zs854owow/" target="_blank">CapCut</a>  
</div>  
</section>  

<footer>  
<p>© 2026 MR TUFAJJOL. All Rights Reserved.</p>  
<p>CapCut Master Creator • Digital Content Creator</p>  
</footer>  
</body>  
</html>  
"""

@app.route("/")
def home():
    return render_template_string(HTML)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)