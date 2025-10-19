<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>AI Performance Predictor - Home</title>
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700&display=swap');

        :root {
            --bg-dark: #020c1b;
            --card-light-bg: #ffffff;
            --card-light-bg-alt: #f0f2f5;
            --text-dark: #1c1e21;
            --text-muted: #606770;
            --shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
            --accent-gradient: linear-gradient(90deg, #8e2de2, #4a00e0);
        }

        * { box-sizing: border-box; margin: 0; padding: 0; }

        body {
            font-family: 'Poppins', sans-serif;
            color: var(--text-dark);
            background-color: var(--bg-dark);
            min-height: 100vh;
            overflow-x: hidden;
        }

        #bg-canvas {
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            z-index: -1;
        }
        
        .navbar {
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 1rem 5%;
            background: rgba(255, 255, 255, 0.9);
            backdrop-filter: blur(10px);
            -webkit-backdrop-filter: blur(10px);
            border-bottom: 1px solid #e0e0e0;
            z-index: 1000;
        }

        .nav-logo {
            font-weight: 700;
            font-size: 1.5rem;
            background: var(--accent-gradient);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            text-decoration: none;
        }

        .nav-links { display: flex; align-items: center; gap: 2rem; }
        .nav-links ul { display: flex; list-style: none; gap: 2rem; }
        .nav-links a { color: var(--text-dark); text-decoration: none; font-weight: 500; transition: color 0.3s; }
        .nav-links a:hover {
            background: var(--accent-gradient);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }
        .nav-cta {
            padding: 0.5rem 1rem;
            border-radius: 6px;
            color: #ffffff;
            background: var(--accent-gradient);
            transition: transform 0.2s, box-shadow 0.2s;
        }
        .nav-cta:hover {
            transform: translateY(-2px);
            box-shadow: 0 4px 15px rgba(142, 45, 226, 0.4);
            color: #ffffff;
        }

        .hamburger { display: none; cursor: pointer; flex-direction: column; gap: 5px; }
        .hamburger .bar { width: 25px; height: 3px; background-color: var(--text-dark); border-radius: 5px; transition: all 0.3s ease-in-out; }

        .container {
            width: 90%;
            max-width: 1100px;
            margin: 0 auto;
            padding: 8rem 1rem 4rem 1rem;
        }

        .content-card {
            background: var(--card-light-bg);
            border-radius: 16px;
            padding: 2.5rem;
            margin-bottom: 3rem;
            box-shadow: var(--shadow);
        }

        .hero { text-align: center; padding: 4rem 0; }
        .hero h1 { font-size: 3.5rem; font-weight: 700; margin-bottom: 1rem; color: #ffffff; min-height: 100px; }
        .hero p { font-size: 1.1rem; color: #a7b2ff; max-width: 700px; margin: 0 auto 2rem auto; }
        .cta-button {
            display: inline-block;
            padding: 0.8rem 2rem;
            border-radius: 8px;
            font-size: 1rem;
            font-weight: 600;
            color: #ffffff;
            text-decoration: none;
            background: var(--accent-gradient);
            transition: all 0.2s ease-in-out;
        }
        .cta-button:hover {
            transform: translateY(-3px);
            box-shadow: 0 4px 20px rgba(142, 45, 226, 0.5);
        }

        .section-title { text-align: center; font-size: 2.5rem; margin-bottom: 3rem; color: var(--text-dark); }
        .features-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: 1.5rem; }
        .feature-card {
            background: var(--card-light-bg-alt);
            border: 1px solid #e0e0e0;
            border-radius: 12px;
            padding: 1.5rem;
            text-align: center;
            transition: transform 0.3s, box-shadow 0.3s;
        }
        .feature-card:hover { transform: translateY(-5px); box-shadow: var(--shadow); }
        .feature-card .icon { font-size: 3rem; margin-bottom: 1rem; }
        .feature-card h3 { font-size: 1.25rem; margin-bottom: 0.5rem; color: var(--text-dark); }
        .feature-card p { color: var(--text-muted); font-size: 0.9rem; }
        .creators-grid { display: flex; justify-content: center; gap: 2rem; flex-wrap: wrap; }
        .creator-card h3 { font-size: 1.2rem; color: var(--text-dark); }
        .footer { text-align: center; padding: 2rem 0; color: #a7b2ff; font-size: 0.9rem; }
        .description-content h3 { font-size: 1.5rem; margin-top: 1.5rem; margin-bottom: 0.5rem; color: var(--text-dark); }
        .description-content p { color: var(--text-muted); line-height: 1.6; margin-bottom: 1rem; }
        .description-content strong { color: var(--text-dark); }


        @media (max-width: 768px) {
            .hero h1 { font-size: 2.5rem; min-height: 80px; }
            .hero p { font-size: 1rem; }
            .section-title { font-size: 2rem; }
            .container { padding: 6rem 1rem 2rem 1rem; }
            .content-card { padding: 1.5rem; }
            .nav-links {
                position: absolute; top: 100%; right: -100%; width: 100%;
                flex-direction: column; background: rgba(255, 255, 255, 0.95);
                backdrop-filter: blur(10px); border-bottom: 1px solid #e0e0e0;
                padding: 2rem; gap: 1.5rem; transition: right 0.4s ease-in-out;
            }
            .nav-links.active { right: 0; }
            .nav-links ul { flex-direction: column; text-align: center; gap: 1.5rem; }
            .hamburger { display: flex; }
            .hamburger.active .bar:nth-child(2) { opacity: 0; }
            .hamburger.active .bar:nth-child(1) { transform: translateY(8px) rotate(45deg); }
            .hamburger.active .bar:nth-child(3) { transform: translateY(-8px) rotate(-45deg); }
        }
    </style>
</head>
<body>
    <canvas id="bg-canvas"></canvas>

    <nav class="navbar">
        <a href="{% url 'home_page' %}" class="nav-logo">Athena AI</a>
        <div class="nav-links">
            <ul>
                <li><a href="#features">Features</a></li>
                <li><a href="#creators">About</a></li>

            </ul>
            <a href="{% url 'predict_page' %}" class="nav-cta">Predictor</a>
        </div>
        <div class="hamburger">
            <span class="bar"></span>
            <span class="bar"></span>
            <span class="bar"></span>
        </div>
    </nav>

    <div class="container">
        <main>
            <section class="hero">
                <h1 id="hero-title" data-text="Unlock Your Academic Potential"></h1>
                <p>Harness the power of AI to analyze your study habits, predict your final grades, and discover the optimal path to academic success. Step into the future of learning.</p>
                <a href="{% url 'predict_page' %}" class="cta-button">Predict My Grade Now</a>
            </section>

            <section id="features" class="content-card">
                <h2 class="section-title">Why Choose Athena AI?</h2>
                <div class="features-grid">
                    <div class="feature-card">
                        <div class="icon">🚀</div>
                        <h3>AI-Powered Precision</h3>
                        <p>Leverage a sophisticated machine learning model trained to provide highly accurate grade predictions based on key academic indicators.</p>
                    </div>
                    <div class="feature-card">
                        <div class="icon">📊</div>
                        <h3>Dynamic Visualization</h3>
                        <p>Instantly see the connection between study hours and potential marks on an interactive graph, making complex data easy to understand.</p>
                    </div>
                    <div class="feature-card">
                        <div class="icon">💎</div>
                        <h3>Personalized Strategy</h3>
                        <p>Receive a tailored recommendation for the optimal number of study hours to help you achieve the best possible grade with your efforts.</p>
                    </div>
                </div>
            </section>

            <section id="creators" class="content-card">
                <h2 class="section-title">Meet The Creators</h2>
                <div class="creators-grid">
                    <div class="creator-card">
                        <h3>Vimal J Mathew</h3>
                    </div>
                    <div class="creator-card">
                        <h3>Chintapenta Srikar</h3>
                    </div>
                </div>
            </section>

            <section id="description" class="content-card">
                <div class="description-content">
                    <h2 class="section-title">Project Description & Usage</h2>
                    <p>This project, **Athena AI Performance Predictor**, was developed by students of **VISAT Engineering College (Vijnan Institute of Science and Technology, Ernakulam)** as part of a college project and demonstration.</p>
                    <h3>How It Works</h3>
                    <p>This tool harnesses a **Machine Learning (ML) model**, which has been trained on a comprehensive dataset, to provide a **highly efficient and accurate prediction** of your score for an upcoming exam.</p>
                    <h3>Key Inputs</h3>
                    <p>The predictor works by taking two core inputs from the user on the next page:</p>
                    <ul>
                        <li>**Your Current Score/Academic Standing:** Enter your marks from previous assignments or internal assessments.</li>
                        <li>**Planned Study Time:** Input the total number of hours you plan to dedicate to studying for the upcoming exam.</li>
                    </ul>
                    <h3>Key Insights</h3>
                    <p>The output provides valuable foresight:</p>
                    <ul>
                        <li>**Prediction:** The system calculates and displays your **expected score** based on the data you enter.</li>
                        <li>**Performance Insight:** It shows you the outcome if you **continue with your current study pattern**.</li>
                        <li>**Optimization:** The platform offers **personalized recommendations** on how much you need to increase your study time to achieve a higher, desired result. By adjusting the study hours input, you can instantly see how improved effort can lead to an increased final score, allowing you to **strategize for success**.</li>
                    </ul>
                </div>
            </section>
        </main>
        <footer class="footer">
            <p>Athena AI Performance Predictor Project</p>
        </footer>
    </div>

    <script>
        document.addEventListener('DOMContentLoaded', () => {
            // --- NEW: Professional Particle Network Background ---
            const canvas = document.getElementById('bg-canvas');
            const ctx = canvas.getContext('2d');
            canvas.width = window.innerWidth;
            canvas.height = window.innerHeight;

            let particlesArray;

            const mouse = {
                x: null,
                y: null,
                radius: (canvas.height / 100) * (canvas.width / 100)
            };

            window.addEventListener('mousemove', (event) => {
                mouse.x = event.x;
                mouse.y = event.y;
            });

            class Particle {
                constructor(x, y, directionX, directionY, size, color) {
                    this.x = x;
                    this.y = y;
                    this.directionX = directionX;
                    this.directionY = directionY;
                    this.size = size;
                    this.color = color;
                }
                draw() {
                    ctx.beginPath();
                    ctx.arc(this.x, this.y, this.size, 0, Math.PI * 2, false);
                    ctx.fillStyle = '#8C90C8';
                    ctx.fill();
                }
                update() {
                    if (this.x > canvas.width || this.x < 0) {
                        this.directionX = -this.directionX;
                    }
                    if (this.y > canvas.height || this.y < 0) {
                        this.directionY = -this.directionY;
                    }
                    this.x += this.directionX;
                    this.y += this.directionY;
                    this.draw();
                }
            }

            function init() {
                particlesArray = [];
                let numberOfParticles = (canvas.height * canvas.width) / 9000;
                for (let i = 0; i < numberOfParticles; i++) {
                    let size = (Math.random() * 2) + 1;
                    let x = (Math.random() * ((innerWidth - size * 2) - (size * 2)) + size * 2);
                    let y = (Math.random() * ((innerHeight - size * 2) - (size * 2)) + size * 2);
                    let directionX = (Math.random() * 0.4) - 0.2;
                    let directionY = (Math.random() * 0.4) - 0.2;
                    let color = '#8C90C8';
                    particlesArray.push(new Particle(x, y, directionX, directionY, size, color));
                }
            }

            function connect() {
                let opacityValue = 1;
                for (let a = 0; a < particlesArray.length; a++) {
                    for (let b = a; b < particlesArray.length; b++) {
                        let distance = ((particlesArray[a].x - particlesArray[b].x) * (particlesArray[a].x - particlesArray[b].x)) +
                            ((particlesArray[a].y - particlesArray[b].y) * (particlesArray[a].y - particlesArray[b].y));
                        if (distance < (canvas.width / 7) * (canvas.height / 7)) {
                            opacityValue = 1 - (distance / 20000);
                            ctx.strokeStyle = `rgba(140, 144, 200, ${opacityValue})`;
                            ctx.lineWidth = 1;
                            ctx.beginPath();
                            ctx.moveTo(particlesArray[a].x, particlesArray[a].y);
                            ctx.lineTo(particlesArray[b].x, particlesArray[b].y);
                            ctx.stroke();
                        }
                    }
                }
            }

            function animate() {
                requestAnimationFrame(animate);
                ctx.clearRect(0, 0, innerWidth, innerHeight);
                for (let i = 0; i < particlesArray.length; i++) {
                    particlesArray[i].update();
                }
                connect();
            }

            window.addEventListener('resize', () => {
                canvas.width = innerWidth;
                canvas.height = innerHeight;
                mouse.radius = (canvas.height / 100) * (canvas.width / 100);
                init();
            });

            window.addEventListener('mouseout', () => {
                mouse.x = undefined;
                mouse.y = undefined;
            });
            
            init();
            animate();

            // --- "DecryptedText" Animation ---
            const heroTitle = document.getElementById('hero-title');
            if (heroTitle) {
                const originalText = heroTitle.dataset.text;
                const chars = "!<>-_\\/[]{}—=+*^?#________";
                let interval = null;
                let iteration = 0;
                setTimeout(() => {
                    interval = setInterval(() => {
                        heroTitle.innerText = originalText.split("")
                            .map((letter, index) => {
                                if (index < iteration) return originalText[index];
                                return chars[Math.floor(Math.random() * chars.length)];
                            })
                            .join("");
                        if (iteration >= originalText.length) clearInterval(interval);
                        iteration += 1 / 3;
                    }, 30);
                }, 500);
            }

            // --- Navbar Functionality ---
            const hamburger = document.querySelector('.hamburger');
            const navLinks = document.querySelector('.nav-links');
            hamburger.addEventListener('click', () => {
                hamburger.classList.toggle('active');
                navLinks.classList.toggle('active');
            });
            document.querySelectorAll('.nav-links a').forEach(link => {
                link.addEventListener('click', () => {
                    if (navLinks.classList.contains('active')) {
                        hamburger.classList.remove('active');
                        navLinks.classList.remove('active');
                    }
                });
            });
        });
    </script>
</body>
</html>