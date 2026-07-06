<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Restoran</title>
  <style>
    * {
      margin: 0;
      padding: 0;
      box-sizing: border-box;
      scroll-behavior: smooth;
    }

    body {
      font-family: Arial, sans-serif;
      line-height: 1.6;
      color: #222;
      background: #fff;
    }

    a {
      text-decoration: none;
      color: inherit;
    }

    ul {
      list-style: none;
    }

    .container {
      width: 90%;
      max-width: 1200px;
      margin: auto;
    }

    .btn {
      display: inline-block;
      background: #fea116;
      color: #fff;
      padding: 12px 24px;
      border-radius: 6px;
      transition: 0.3s;
      font-weight: bold;
      border: none;
      cursor: pointer;
    }

    .btn:hover {
      background: #e48d0c;
    }

    .section-title {
      color: #fea116;
      font-size: 18px;
      margin-bottom: 10px;
      text-transform: uppercase;
      letter-spacing: 1px;
    }

    .section-heading {
      font-size: 36px;
      margin-bottom: 20px;
    }

    header {
      background: #0f172b;
      color: #fff;
      position: sticky;
      top: 0;
      z-index: 1000;
    }

    .navbar {
      display: flex;
      justify-content: space-between;
      align-items: center;
      padding: 16px 0;
    }

    .logo {
      font-size: 28px;
      font-weight: bold;
      color: #fea116;
    }

    .nav-links {
      display: flex;
      gap: 20px;
      align-items: center;
    }

    .nav-links a:hover {
      color: #fea116;
    }

    .menu-toggle {
      display: none;
      font-size: 28px;
      cursor: pointer;
    }

    .hero {
      background: linear-gradient(rgba(15, 23, 43, 0.75), rgba(15, 23, 43, 0.75)),
        url("[images.unsplash.com](https://images.unsplash.com/photo-1517248135467-4c7edcad34c4?auto=format&fit=crop&w=1400&q=80)") center/cover no-repeat;
      color: #fff;
      min-height: 90vh;
      display: flex;
      align-items: center;
    }

    .hero-content {
      max-width: 650px;
      padding: 60px 0;
    }

    .hero h1 {
      font-size: 56px;
      margin-bottom: 20px;
    }

    .hero p {
      margin-bottom: 25px;
      font-size: 18px;
    }

    .features {
      padding: 80px 0;
      background: #f8f9fa;
    }

    .feature-grid {
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 20px;
    }

    .feature-box {
      background: #fff;
      padding: 30px 20px;
      border-radius: 10px;
      box-shadow: 0 5px 20px rgba(0,0,0,0.08);
      text-align: center;
    }

    .feature-box .icon {
      font-size: 36px;
      margin-bottom: 15px;
    }

    .feature-box h3 {
      margin-bottom: 10px;
      color: #0f172b;
    }

    .about {
      padding: 80px 0;
    }

    .about-grid {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 40px;
      align-items: center;
    }

    .about img {
      width: 100%;
      border-radius: 12px;
      box-shadow: 0 5px 20px rgba(0,0,0,0.1);
    }

    .stats {
      display: flex;
      gap: 30px;
      margin: 25px 0;
      flex-wrap: wrap;
    }

    .stat {
      background: #f8f9fa;
      padding: 20px;
      border-left: 5px solid #fea116;
      border-radius: 8px;
      min-width: 180px;
    }

    .stat h3 {
      font-size: 30px;
      color: #fea116;
    }

    .menu-section {
      padding: 80px 0;
      background: #f8f9fa;
    }

    .menu-tabs {
      display: flex;
      gap: 15px;
      margin-bottom: 30px;
      flex-wrap: wrap;
    }

    .tab-btn {
      padding: 10px 20px;
      border: 2px solid #fea116;
      background: #fff;
      cursor: pointer;
      border-radius: 6px;
      font-weight: bold;
    }

    .tab-btn.active,
    .tab-btn:hover {
      background: #fea116;
      color: #fff;
    }

    .menu-grid {
      display: grid;
      grid-template-columns: repeat(2, 1fr);
      gap: 20px;
    }

    .menu-item {
      background: #fff;
      padding: 20px;
      border-radius: 10px;
      box-shadow: 0 5px 20px rgba(0,0,0,0.06);
      display: flex;
      justify-content: space-between;
      gap: 20px;
    }

    .menu-item h4 {
      color: #0f172b;
      margin-bottom: 8px;
    }

    .price {
      color: #fea116;
      font-weight: bold;
      white-space: nowrap;
    }

    .reservation {
      padding: 80px 0;
    }

    .reservation-grid {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 40px;
      align-items: center;
    }

    .video-box {
      background: linear-gradient(rgba(15, 23, 43, 0.7), rgba(15, 23, 43, 0.7)),
        url("[images.unsplash.com](https://images.unsplash.com/photo-1552566626-52f8b828add9?auto=format&fit=crop&w=1200&q=80)") center/cover no-repeat;
      min-height: 400px;
      border-radius: 12px;
      display: flex;
      justify-content: center;
      align-items: center;
      color: #fff;
      font-size: 50px;
    }

    form {
      background: #0f172b;
      color: #fff;
      padding: 30px;
      border-radius: 12px;
    }

    .form-group {
      margin-bottom: 15px;
    }

    .form-group input,
    .form-group textarea,
    .form-group select {
      width: 100%;
      padding: 12px;
      border: none;
      border-radius: 6px;
      margin-top: 6px;
      font-size: 15px;
    }

    textarea {
      resize: vertical;
      min-height: 120px;
    }

    .team {
      padding: 80px 0;
      background: #f8f9fa;
    }

    .team-grid {
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 20px;
    }

    .team-card {
      background: #fff;
      text-align: center;
      padding: 20px;
      border-radius: 10px;
      box-shadow: 0 5px 20px rgba(0,0,0,0.06);
    }

    .team-card img {
      width: 100%;
      height: 260px;
      object-fit: cover;
      border-radius: 10px;
      margin-bottom: 15px;
    }

    .testimonial {
      padding: 80px 0;
    }

    .testimonial-grid {
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 20px;
    }

    .testimonial-card {
      background: #f8f9fa;
      padding: 25px;
      border-radius: 10px;
      box-shadow: 0 5px 20px rgba(0,0,0,0.05);
    }

    .testimonial-card img {
      width: 60px;
      height: 60px;
      object-fit: cover;
      border-radius: 50%;
      margin: 15px 0 10px;
    }

    footer {
      background: #0f172b;
      color: #fff;
      padding: 60px 0 20px;
    }

    .footer-grid {
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 30px;
      margin-bottom: 30px;
    }

    footer h3 {
      color: #fea116;
      margin-bottom: 15px;
    }

    footer p,
    footer li,
    footer a {
      color: #ddd;
      margin-bottom: 10px;
      display: block;
    }

    .newsletter {
      display: flex;
      gap: 10px;
      margin-top: 10px;
    }

    .newsletter input {
      flex: 1;
      padding: 10px;
      border-radius: 6px;
      border: none;
    }

    .copyright {
      border-top: 1px solid rgba(255,255,255,0.1);
      padding-top: 20px;
      text-align: center;
      color: #ccc;
    }

    @media (max-width: 992px) {
      .feature-grid,
      .team-grid,
      .testimonial-grid,
      .footer-grid {
        grid-template-columns: repeat(2, 1fr);
      }

      .about-grid,
      .reservation-grid,
      .menu-grid {
        grid-template-columns: 1fr;
      }

      .hero h1 {
        font-size: 42px;
      }
    }

    @media (max-width: 768px) {
      .nav-links {
        display: none;
        position: absolute;
        top: 70px;
        right: 5%;
        background: #0f172b;
        flex-direction: column;
        width: 220px;
        padding: 20px;
        border-radius: 10px;
      }

      .nav-links.show {
        display: flex;
      }

      .menu-toggle {
        display: block;
      }

      .feature-grid,
      .team-grid,
      .testimonial-grid,
      .footer-grid {
        grid-template-columns: 1fr;
      }

      .hero h1 {
        font-size: 34px;
      }

      .section-heading {
        font-size: 28px;
      }
    }
  </style>
</head>
<body>
  <header>
    <div class="container navbar">
      <div class="logo">🍴 Restoran</div>
      <nav class="nav-links" id="navLinks">
        <a href="#home">Home</a>
        <a href="#about">About</a>
        <a href="#menu">Menu</a>
        <a href="#booking">Booking</a>
        <a href="#team">Team</a>
        <a href="#contact">Contact</a>
        <a href="#booking" class="btn">Book A Table</a>
      </nav>
      <div class="menu-toggle" id="menuToggle">☰</div>
    </div>
  </header>

  <section class="hero" id="home">
    <div class="container hero-content">
      <h1>Enjoy Our Delicious Meal</h1>
      <p>
        Tempor erat elitr rebum at clita. Diam dolor diam ipsum sit. Aliqu diam
        amet diam et eos. Clita erat ipsum et lorem et sit.
      </p>
      <a href="#booking" class="btn">Book A Table</a>
    </div>
  </section>

  <section class="features">
    <div class="container feature-grid">
      <div class="feature-box">
        <div class="icon">👨‍🍳</div>
        <h3>Master Chefs</h3>
        <p>Diam elitr kasd sed at elitr sed ipsum justo dolor sed clita amet diam.</p>
      </div>
      <div class="feature-box">
        <div class="icon">🍽️</div>
        <h3>Quality Food</h3>
        <p>Diam elitr kasd sed at elitr sed ipsum justo dolor sed clita amet diam.</p>
      </div>
      <div class="feature-box">
        <div class="icon">🛒</div>
        <h3>Online Order</h3>
        <p>Diam elitr kasd sed at elitr sed ipsum justo dolor sed clita amet diam.</p>
      </div>
      <div class="feature-box">
        <div class="icon">🎧</div>
        <h3>24/7 Service</h3>
        <p>Diam elitr kasd sed at elitr sed ipsum justo dolor sed clita amet diam.</p>
      </div>
    </div>
  </section>

  <section class="about" id="about">
    <div class="container about-grid">
      <img src="[images.unsplash.com](https://images.unsplash.com/photo-1414235077428-338989a2e8c0?auto=format&fit=crop&w=1000&q=80)" alt="Restaurant interior" />
      <div>
        <p class="section-title">About Us</p>
        <h2 class="section-heading">Welcome to 🍴 Restoran</h2>
        <p>
          Tempor erat elitr rebum at clita. Diam dolor diam ipsum sit. Aliqu diam
          amet diam et eos erat ipsum et lorem et sit, sed stet lorem sit.
        </p>
        <br />
        <p>
          Tempor erat elitr rebum at clita. Diam dolor diam ipsum sit. Aliqu diam
          amet diam et eos. Clita erat ipsum et lorem et sit, sed stet lorem sit
          clita duo justo magna dolore erat amet.
        </p>

        <div class="stats">
          <div class="stat">
            <h3>15</h3>
            <p>Years of Experience</p>
          </div>
          <div class="stat">
            <h3>50</h3>
            <p>Popular Master Chefs</p>
          </div>
        </div>

        <a href="#menu" class="btn">Read More</a>
      </div>
    </div>
  </section>

  <section class="menu-section" id="menu">
    <div class="container">
      <p class="section-title">Food Menu</p>
      <h2 class="section-heading">Most Popular Items</h2>

      <div class="menu-tabs">
        <button class="tab-btn active" onclick="filterMenu('all', this)">Popular</button>
        <button class="tab-btn" onclick="filterMenu('breakfast', this)">Breakfast</button>
        <button class="tab-btn" onclick="filterMenu('lunch', this)">Lunch</button>
        <button class="tab-btn" onclick="filterMenu('dinner', this)">Dinner</button>
      </div>

      <div class="menu-grid" id="menuGrid">
        <div class="menu-item breakfast">
          <div>
            <h4>Chicken Burger</h4>
            <p>Ipsum ipsum clita erat amet dolor justo diam.</p>
          </div>
          <div class="price">$115</div>
        </div>

        <div class="menu-item lunch">
          <div>
            <h4>Grilled Sandwich</h4>
            <p>Ipsum ipsum clita erat amet dolor justo diam.</p>
          </div>
          <div class="price">$90</div>
        </div>

        <div class="menu-item dinner">
          <div>
            <h4>Pasta Alfredo</h4>
            <p>Ipsum ipsum clita erat amet dolor justo diam.</p>
          </div>
          <div class="price">$130</div>
        </div>

        <div class="menu-item breakfast">
          <div>
            <h4>Cheese Omelette</h4>
            <p>Ipsum ipsum clita erat amet dolor justo diam.</p>
          </div>
          <div class="price">$80</div>
        </div>

        <div class="menu-item lunch">
          <div>
            <h4>Veg Burger</h4>
            <p>Ipsum ipsum clita erat amet dolor justo diam.</p>
          </div>
          <div class="price">$95</div>
        </div>

        <div class="menu-item dinner">
          <div>
            <h4>Roasted Chicken</h4>
            <p>Ipsum ipsum clita erat amet dolor justo diam.</p>
          </div>
          <div class="price">$150</div>
        </div>
      </div>
    </div>
  </section>

  <section class="reservation" id="booking">
    <div class="container reservation-grid">
      <div class="video-box">▶</div>

      <form>
        <p class="section-title">Reservation</p>
        <h2 class="section-heading" style="color: #fff;">Book A Table Online</h2>

        <div class="form-group">
          <label>Your Name</label>
          <input type="text" placeholder="Your Name" required />
        </div>

        <div class="form-group">
          <label>Your Email</label>
          <input type="email" placeholder="Your Email" required />
        </div>

        <div class="form-group">
          <label>Date & Time</label>
          <input type="datetime-local" required />
        </div>

        <div class="form-group">
          <label>No Of People</label>
          <select required>
            <option value="">Select</option>
            <option>1 Person</option>
            <option>2 People</option>
            <option>3 People</option>
            <option>4 People</option>
            <option>5+ People</option>
          </select>
        </div>

        <div class="form-group">
          <label>Special Request</label>
          <textarea placeholder="Special Request"></textarea>
        </div>

        <button type="submit" class="btn" style="width: 100%;">Book Now</button>
      </form>
    </div>
  </section>

  <section class="team" id="team">
    <div class="container">
      <p class="section-title">Team Members</p>
      <h2 class="section-heading">Our Master Chefs</h2>

      <div class="team-grid">
        <div class="team-card">
          <img src="[images.unsplash.com](https://images.unsplash.com/photo-1600565193348-f74bd3c7ccdf?auto=format&fit=crop&w=700&q=80)" alt="Chef 1" />
          <h3>Full Name</h3>
          <p>Designation</p>
        </div>

        <div class="team-card">
          <img src="[images.unsplash.com](https://images.unsplash.com/photo-1559339352-11d035aa65de?auto=format&fit=crop&w=700&q=80)" alt="Chef 2" />
          <h3>Full Name</h3>
          <p>Designation</p>
        </div>

        <div class="team-card">
          <img src="[images.unsplash.com](https://images.unsplash.com/photo-1577219491135-ce391730fb2c?auto=format&fit=crop&w=700&q=80)" alt="Chef 3" />
          <h3>Full Name</h3>
          <p>Designation</p>
        </div>

        <div class="team-card">
          <img src="[images.unsplash.com](https://images.unsplash.com/photo-1600891964092-4316c288032e?auto=format&fit=crop&w=700&q=80)" alt="Chef 4" />
          <h3>Full Name</h3>
          <p>Designation</p>
        </div>
      </div>
    </div>
  </section>

  <section class="testimonial">
    <div class="container">
      <p class="section-title">Testimonial</p>
      <h2 class="section-heading">Our Clients Say!!!</h2>

      <div class="testimonial-grid">
        <div class="testimonial-card">
          <p>"Dolor et eos labore, stet justo sed est sed. Diam sed sed dolor stet amet eirmod eos labore diam."</p>
          <img src="[randomuser.me](https://randomuser.me/api/portraits/women/44.jpg)" alt="Client 1" />
          <h4>Client Name</h4>
          <p>Profession</p>
        </div>

        <div class="testimonial-card">
          <p>"Dolor et eos labore, stet justo sed est sed. Diam sed sed dolor stet amet eirmod eos labore diam."</p>
          <img src="[randomuser.me](https://randomuser.me/api/portraits/men/32.jpg)" alt="Client 2" />
          <h4>Client Name</h4>
          <p>Profession</p>
        </div>

        <div class="testimonial-card">
          <p>"Dolor et eos labore, stet justo sed est sed. Diam sed sed dolor stet amet eirmod eos labore diam."</p>
          <img src="[randomuser.me](https://randomuser.me/api/portraits/women/68.jpg)" alt="Client 3" />
          <h4>Client Name</h4>
          <p>Profession</p>
        </div>
      </div>
    </div>
  </section>

  <footer id="contact">
    <div class="container">
      <div class="footer-grid">
        <div>
          <h3>Company</h3>
          <a href="#about">About Us</a>
          <a href="#contact">Contact Us</a>
          <a href="#booking">Reservation</a>
          <a href="#">Privacy Policy</a>
          <a href="#">Terms & Condition</a>
        </div>

        <div>
          <h3>Contact</h3>
          <p>📍 123 Street, New York, USA</p>
          <p>📞 +012 345 67890</p>
          <p>✉ info@example.com</p>
        </div>

        <div>
          <h3>Opening</h3>
          <p><strong>Monday - Saturday</strong></p>
          <p>09AM - 09PM</p>
          <p><strong>Sunday</strong></p>
          <p>10AM - 08PM</p>
        </div>

        <div>
          <h3>Newsletter</h3>
          <p>Dolor amet sit justo amet elitr clita ipsum elitr est.</p>
          <div class="newsletter">
            <input type="email" placeholder="Your email" />
            <button class="btn">Sign Up</button>
          </div>
        </div>
      </div>

      <div class="copyright">
        <p>© Your Site Name, All Right Reserved. Designed by HTML Codex. Distributed by ThemeWagon.</p>
      </div>
    </div>
  </footer>

  <script>
    const menuToggle = document.getElementById("menuToggle");
    const navLinks = document.getElementById("navLinks");

    menuToggle.addEventListener("click", () => {
      navLinks.classList.toggle("show");
    });

    function filterMenu(category, button) {
      const items = document.querySelectorAll(".menu-item");
      const buttons = document.querySelectorAll(".tab-btn");

      buttons.forEach(btn => btn.classList.remove("active"));
      button.classList.add("active");

      items.forEach(item => {
        if (category === "all" || item.classList.contains(category)) {
          item.style.display = "flex";
        } else {
          item.style.display = "none";
        }
      });
    }
  </script>
</body>
</html>
