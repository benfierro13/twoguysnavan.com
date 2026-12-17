#!/usr/bin/env python3
"""Generates the static HTML pages for twoguysnavan.com with a shared header/footer."""
import os, sys

OUT = sys.argv[1]
DOMAIN = "https://twoguysnavan.com"
EMAIL = "BenFierro@twoguysnavan.com"
FACEBOOK = "https://www.facebook.com/profile.php?id=61597430529154"
FB_ICON = '<svg class="fb-icon" viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path fill="currentColor" d="M24 12.07C24 5.4 18.63 0 12 0S0 5.4 0 12.07C0 18.1 4.39 23.1 10.13 24v-8.44H7.08v-3.49h3.05V9.41c0-3.02 1.8-4.7 4.54-4.7 1.31 0 2.68.24 2.68.24v2.97h-1.51c-1.49 0-1.95.93-1.95 1.88v2.27h3.33l-.53 3.49h-2.8V24C19.61 23.1 24 18.1 24 12.07z"/></svg>'
BEN = ("Ben", "201-961-5535", "+12019615535")
LOU = ("Lou", "201-551-2718", "+12015512718")
TOWNS = [("Ewing", "NJ"), ("Trenton", "NJ"), ("Princeton", "NJ"), ("Lambertville", "NJ"),
         ("Flemington", "NJ"), ("New Brunswick", "NJ"), ("East Windsor", "NJ"),
         ("Levittown", "PA"), ("Langhorne", "PA"), ("New Hope", "PA")]

NAV = [("index.html", "Home"), ("about.html", "About"), ("services.html", "Services"),
       ("contact.html", "Contact")]

def towns_html():
    return '<ul class="towns">' + "".join(
        f'<li>{t}<span class="st">{s}</span></li>' for t, s in TOWNS) + "</ul>"

def page(filename, title, description, body, active=None):
    nav = "".join(
        f'<a href="{href}"{" aria-current=\"page\"" if href == active else ""}>{label}</a>'
        for href, label in NAV)
    book_current = ' aria-current="page"' if active == "booking.html" else ""
    canonical = DOMAIN + "/" + ("" if filename == "index.html" else filename)
    full_title = title if filename == "index.html" else f"{title} | Two Guys and a Van"
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{full_title}</title>
<meta name="description" content="{description}">
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="website">
<meta property="og:title" content="{full_title}">
<meta property="og:description" content="{description}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{DOMAIN}/images/logo-square.jpg">
<meta name="theme-color" content="#0b0b0c">
<link rel="icon" href="images/favicon.svg" type="image/svg+xml">
<link rel="icon" href="images/favicon.png" type="image/png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Anton&family=Inter:wght@400;500;600;700&family=Oswald:wght@500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/style.css">
</head>
<body>
<a class="skip-link" href="#main">Skip to content</a>
<div class="topbar">
  <div class="container">
    <span class="area">Serving Mercer, Bucks &amp; surrounding NJ/PA towns</span>
    <span class="phones">
      <a href="tel:{BEN[2]}">Ben: {BEN[1]}</a>
      <a href="tel:{LOU[2]}">Lou: {LOU[1]}</a>
    </span>
  </div>
</div>
<header class="site-header">
  <div class="container">
    <a class="brand" href="index.html" aria-label="Two Guys and a Van, home">
      <img src="images/logo-600.webp" alt="Two Guys and a Van, Ewing, New Jersey" width="600" height="374">
    </a>
    <button class="menu-toggle" aria-expanded="false" aria-controls="site-nav">Menu</button>
    <nav class="nav" id="site-nav" aria-label="Main">
      {nav}
      <a class="btn" href="booking.html"{book_current}>Book / Get a Quote</a>
    </nav>
  </div>
</header>
<main id="main">
{body}
</main>
<footer class="site-footer">
  <div class="container">
    <div class="footer-grid">
      <div>
        <img class="footer-logo" src="images/logo-600.webp" alt="Two Guys and a Van" width="600" height="374" loading="lazy">
        <p>Local van help from Ewing, NJ. Moves, pickups, deliveries, hauling and more, usually for less than the big companies.</p>
      </div>
      <div>
        <h4>Pages</h4>
        <ul>
          <li><a href="index.html">Home</a></li>
          <li><a href="about.html">About Us</a></li>
          <li><a href="services.html">Services</a></li>
          <li><a href="booking.html">Booking &amp; Pricing</a></li>
          <li><a href="contact.html">Contact</a></li>
        </ul>
      </div>
      <div>
        <h4>Service Area</h4>
        <ul>
          {"".join(f"<li>{t}, {s}</li>" for t, s in TOWNS[:5])}
          <li><a href="contact.html#area">+ more towns</a></li>
        </ul>
      </div>
      <div>
        <h4>Contact</h4>
        <ul>
          <li><a href="tel:{BEN[2]}">Ben: {BEN[1]}</a></li>
          <li><a href="tel:{LOU[2]}">Lou: {LOU[1]}</a></li>
          <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
          <li>Ewing, New Jersey</li>
          <li><a class="fb-link" href="{FACEBOOK}" target="_blank" rel="noopener">{FB_ICON} Follow us on Facebook</a></li>
        </ul>
      </div>
    </div>
    <div class="footer-bottom">
      <span>&copy; <span id="year">2026</span> Two Guys and a Van. All rights reserved.</span>
      <span>Ewing, NJ</span>
    </div>
  </div>
</footer>
<div class="mobile-call">
  <a href="tel:{BEN[2]}">Call Now</a>
  <a href="booking.html">Get a Quote</a>
</div>
<script src="js/main.js"></script>
</body>
</html>
"""

CTA = f"""
<section class="cta-band">
  <div class="container">
    <div>
      <h2>Need a van? Call the guys.</h2>
      <p>Tell us what you need moved and we'll get back to you with a price, fast.</p>
    </div>
    <div class="btn-row">
      <a class="btn" href="booking.html">Get a Free Quote</a>
      <a class="btn btn-outline" href="tel:{BEN[2]}">Call {BEN[1]}</a>
    </div>
  </div>
</section>"""

# ------------------------------------------------------------------ HOME
schema = f"""<script type="application/ld+json">
{{"@context":"https://schema.org","@type":"MovingCompany","name":"Two Guys and a Van",
"url":"{DOMAIN}/","logo":"{DOMAIN}/images/logo-square.jpg","image":"{DOMAIN}/images/team.jpg",
"email":"{EMAIL}","telephone":"{BEN[2]}",
"address":{{"@type":"PostalAddress","addressLocality":"Ewing","addressRegion":"NJ","addressCountry":"US"}},
"sameAs":["{FACEBOOK}"],
"areaServed":[{",".join(f'"{t}, {s}"' for t, s in TOWNS)}]}}
</script>"""

home = f"""{schema}
<section class="hero-full">
  <img class="hero-bg" src="images/team.webp" alt="Ben and Lou with the Two Guys and a Van work van" width="1320" height="1301">
  <div class="container hero-full-inner">
    <span class="eyebrow">Ewing &middot; New Jersey</span>
    <h1>Need a van?<br><span class="accent">You've got two guys.</span></h1>
    <p class="lead">We're Ben and Lou. Whether it's one couch or a whole apartment, a Marketplace find or a garage full of junk, we'll load it, haul it and get it where it's going, for less than the big companies charge.</p>
    <div class="btn-row">
      <a class="btn" href="booking.html">Get a Free Quote</a>
      <a class="btn btn-outline" href="tel:{BEN[2]}">Call {BEN[1]}</a>
    </div>
  </div>
</section>

<div class="strip">
  <div class="container">
    <span>Moves</span><span>Pickups</span><span>Deliveries</span><span>Junk Hauling</span><span>Dorm Moves</span><span>Anything You Need a Van For</span>
  </div>
</div>

<section class="section">
  <div class="container">
    <div class="section-head center">
      <span class="eyebrow">Skip the rental truck</span>
      <h2>Big jobs, small jobs, odd jobs</h2>
      <p>Most jobs don't need a 26-foot truck and a crew of five. They need a van and two people who show up. That's us.</p>
    </div>
    <div class="compare">
      <div class="compare-col">
        <h3>The big moving companies</h3>
        <ul>
          <li>Priced for full-house moves</li>
          <li>Often booked weeks out</li>
          <li>Call centers and dispatchers</li>
          <li>Not interested in one-item jobs</li>
        </ul>
      </div>
      <div class="compare-col ours">
        <h3>Two Guys and a Van</h3>
        <ul>
          <li>Priced for the job you actually have</li>
          <li>Same-week, often next-day</li>
          <li>Talk to Ben or Lou directly</li>
          <li>No job too small, even one item</li>
        </ul>
      </div>
    </div>
  </div>
</section>

<section class="section section-alt">
  <div class="container split split-top">
    <div>
      <span class="eyebrow">What we do</span>
      <h2 style="font-size:clamp(34px,4.4vw,52px)">If it fits in the van, we'll move it.</h2>
      <p style="color:var(--muted);font-size:18px">Here's what people call us for most. Don't see your job? Ask anyway. The answer is usually yes.</p>
      <a class="btn btn-dark" href="services.html" style="margin-top:8px">See All Services</a>
    </div>
    <ul class="svc-list">
      <li><a href="services.html"><span class="n">01</span><span><strong>Furniture moves</strong>Couches, beds, dressers and tables, across the house or across town.</span><span class="arrow">&rarr;</span></a></li>
      <li><a href="services.html"><span class="n">02</span><span><strong>Small &amp; apartment moves</strong>Studios, one-bedrooms and partial moves without the big-truck price.</span><span class="arrow">&rarr;</span></a></li>
      <li><a href="services.html"><span class="n">03</span><span><strong>Pickups &amp; deliveries</strong>Marketplace, Craigslist, IKEA, Home Depot. You buy it, we bring it home.</span><span class="arrow">&rarr;</span></a></li>
      <li><a href="services.html"><span class="n">04</span><span><strong>Dorm &amp; student moves</strong>Move-in and move-out days around Princeton, New Brunswick and Ewing.</span><span class="arrow">&rarr;</span></a></li>
      <li><a href="services.html"><span class="n">05</span><span><strong>Junk removal &amp; hauling</strong>Garage cleanouts, old furniture and debris, loaded up and gone.</span><span class="arrow">&rarr;</span></a></li>
    </ul>
  </div>
</section>

<section class="section section-dark">
  <div class="container">
    <div class="section-head center">
      <span class="eyebrow">How it works</span>
      <h2>Three steps. That's it.</h2>
    </div>
    <div class="grid grid-3 steps">
      <div class="step"><h3>Tell us the job</h3><p>Fill out the quote form or just call. What's moving, where from, and where to.</p></div>
      <div class="step"><h3>Get a real price</h3><p>We get back to you fast with a straight price. No hidden fees, no pressure.</p></div>
      <div class="step"><h3>We handle the rest</h3><p>We show up on time, load it, haul it and drop it off right where you want it.</p></div>
    </div>
  </div>
</section>

<section class="section">
  <div class="container area-row">
    <div>
      <span class="eyebrow">Where we work</span>
      <h2 style="font-size:clamp(34px,4.4vw,52px)">Ewing and beyond</h2>
      <p style="color:var(--muted);font-size:18px">We're based in Ewing and cover towns across Mercer County, Central Jersey and Bucks County, PA.</p>
    </div>
    {towns_html()}
  </div>
</section>
{CTA}"""

# ------------------------------------------------------------------ ABOUT
about = f"""
<section class="page-hero">
  <div class="container">
    <span class="eyebrow">About us</span>
    <h1>Two guys. One van. Your stuff.</h1>
    <p>We're Ben and Lou, two local guys from Ewing, New Jersey, who got tired of seeing people overpay for simple jobs.</p>
  </div>
</section>

<section class="section">
  <div class="container split">
    <div class="prose">
      <h2 style="margin-top:0">Our story</h2>
      <p>It started the way most good ideas do. Friends and neighbors kept asking us for help. Someone needed a couch picked up from Marketplace. Someone else was moving out of a dorm. A family needed to clear out a garage. Every time, the choices were the same: rent a truck and do it yourself, or pay a big-name moving company a lot of money for a job that takes an hour.</p>
      <p>We had a van, a strong back each, and a free weekend. So we started saying yes. <strong>Two Guys and a Van</strong> grew out of that.</p>
      <p>The idea is simple. <strong>If you need a van for any reason, call us.</strong> We'll get there fast, do the job right, and charge you a fair price that's usually well under what the national companies quote.</p>
    </div>
    <div>
      <img src="images/team.webp" alt="Ben and Lou with the Two Guys and a Van van" width="1320" height="1301" loading="lazy">
    </div>
  </div>
</section>

<section class="section section-alt">
  <div class="container prose" style="max-width:900px">
    <p class="pull">No call centers. No giant trucks. Just two guys who show up and get it done.</p>
    <h2>What we stand for</h2>
    <p><strong>Honest pricing.</strong> You'll know what the job costs before we start. No surprise fees tacked on at the end.</p>
    <p><strong>Showing up.</strong> When we give you a time, we're there. Being reliable is the whole point.</p>
    <p><strong>Treating your things with care.</strong> We wrap, strap, and handle your belongings like they're ours, whether it's a family heirloom or a $40 Marketplace dresser.</p>
    <p><strong>Being part of the community.</strong> We live here too. Every job we do is for a neighbor, and we want you to call us again and tell your friends.</p>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="section-head center">
      <span class="eyebrow">Meet the guys</span>
      <h2>Talk to us directly</h2>
    </div>
    <div class="grid grid-2 team-cards" style="max-width:780px;margin:0 auto">
      <div class="card">
        <div class="avatar">B</div>
        <h3>Ben</h3>
        <p>Co-owner. Handles scheduling, quotes and heavy lifting.</p>
        <p style="margin-top:12px"><a class="phone" href="tel:{BEN[2]}">{BEN[1]}</a></p>
      </div>
      <div class="card">
        <div class="avatar">L</div>
        <h3>Lou</h3>
        <p>Co-owner. Handles the driving, loading and heavy lifting.</p>
        <p style="margin-top:12px"><a class="phone" href="tel:{LOU[2]}">{LOU[1]}</a></p>
      </div>
    </div>
  </div>
</section>
{CTA}"""

# ------------------------------------------------------------------ SERVICES
def svc(icon, title, text, items):
    lis = "".join(f"<li>{i}</li>" for i in items)
    return f'<div class="card"><div class="icon">{icon}</div><h3>{title}</h3><p>{text}</p><ul>{lis}</ul></div>'

services = f"""
<section class="page-hero">
  <div class="container">
    <span class="eyebrow">Services</span>
    <h1>If you need a van, we've got you</h1>
    <p>Here's what people usually call us for. If your job isn't on the list, call anyway. Chances are we can do it.</p>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="grid grid-3">
      {svc("🛋️", "Furniture Moving", "Single items or a whole room, moved with care.", ["Couches, sectionals &amp; recliners", "Beds, mattresses &amp; dressers", "Tables, desks &amp; shelving", "Moving within the same home"])}
      {svc("📦", "Small Moves", "Right-sized help when a full moving crew is too much.", ["Studio &amp; 1-bedroom apartments", "Partial moves / a few rooms", "Moving in with someone", "Loading &amp; unloading help"])}
      {svc("🛒", "Store &amp; Marketplace Pickups", "You found it, we'll get it home.", ["Facebook Marketplace &amp; Craigslist", "IKEA, Home Depot, Lowe's, Costco", "Estate sale &amp; yard sale finds", "Appliance pickups"])}
      {svc("🎓", "Dorm &amp; Student Moves", "Move-in and move-out days made easy.", ["Princeton &amp; New Brunswick area", "Ewing &amp; Trenton area colleges", "Summer storage runs", "Apartment-to-home trips"])}
      {svc("🗑️", "Junk Removal &amp; Hauling", "We load it and haul it away so you don't have to.", ["Old furniture &amp; mattresses", "Garage, basement &amp; attic cleanouts", "Yard waste &amp; debris", "Post-move leftovers"])}
      {svc("🏬", "Storage Unit Moves", "In or out of storage, without the rental truck.", ["Moving into a storage unit", "Clearing out a unit", "Unit-to-unit transfers", "Organizing &amp; loading help"])}
      {svc("🎁", "Donation Drop-offs", "Clearing things out for a good cause.", ["Goodwill, Habitat ReStore &amp; more", "Furniture banks", "Church &amp; charity drives", "Multiple stops in one trip"])}
      {svc("🏢", "Small Business Deliveries", "An extra van when you need one.", ["Local deliveries for shops", "Inventory &amp; equipment moves", "Office furniture", "Market &amp; pop-up setups"])}
      {svc("🎪", "Events &amp; Everything Else", "Seriously, ask us. It's what we're here for.", ["Party &amp; event equipment", "Sports gear &amp; band equipment", "Holiday decorations", "Whatever you need a van for"])}
    </div>
  </div>
</section>

<section class="section section-dark">
  <div class="container split">
    <div>
      <span class="eyebrow">Where we go</span>
      <h2 style="font-size:clamp(34px,4.4vw,52px)">Our service area</h2>
      <p style="color:var(--muted-dark)">We're based in Ewing, NJ and regularly work in the towns below, plus everywhere in between. Going a little farther? Let us know and we'll work something out.</p>
    </div>
    <div>{towns_html()}</div>
  </div>
</section>
{CTA}"""

# ------------------------------------------------------------------ BOOKING
service_opts = ["Furniture moving", "Small / apartment move", "Store or Marketplace pickup",
                "Dorm / student move", "Junk removal / hauling", "Storage unit move",
                "Donation drop-off", "Business delivery", "Something else"]
booking = f"""
<section class="page-hero">
  <div class="container">
    <span class="eyebrow">Booking &amp; Pricing</span>
    <h1>Get your free quote</h1>
    <p>Every job is different, so we price each one individually. Tell us about yours below and we'll get back to you quickly with a fair, upfront price.</p>
  </div>
</section>

<section class="section section-alt">
  <div class="container">
    <div class="section-head">
      <span class="eyebrow">How we price</span>
      <h2>Simple, fair, upfront</h2>
      <p>No hidden fees and no surprises. Your price comes down to a few things:</p>
    </div>
    <div class="grid grid-4 price-factors">
      <div class="card"><h3>What's moving</h3><p>How many items, and how big or heavy they are.</p></div>
      <div class="card"><h3>Distance</h3><p>How far it's going between pickup and drop-off.</p></div>
      <div class="card"><h3>Stairs &amp; access</h3><p>Stairs, elevators, and long carries from the door.</p></div>
      <div class="card"><h3>Time needed</h3><p>How long the job takes to load, drive and unload.</p></div>
    </div>
    <p class="notice" style="margin-top:28px"><strong>Our promise:</strong> we aim to beat the big-name companies on price. Got a quote from someone else? Mention it in your description and we'll do our best to come in under it.</p>
  </div>
</section>

<section class="section" id="quote">
  <div class="container form-wrap">
    <form class="form-card" id="quote-form" action="https://api.web3forms.com/submit" method="POST" novalidate>
      <h2>Request a quote</h2>
      <p style="color:var(--muted)">Fields marked <span style="color:#c0392b">*</span> are required. We'll reply as soon as we can, usually the same day.</p>

      <input type="hidden" name="access_key" value="722427d1-3a26-45fd-aaa8-1635bea5d9dc">
      <input type="hidden" name="subject" value="New quote request: Two Guys and a Van website">
      <input type="hidden" name="from_name" value="Two Guys and a Van Website">
      <input type="hidden" name="redirect" value="{DOMAIN}/thank-you.html">
      <input type="checkbox" name="botcheck" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">

      <fieldset>
        <legend>Your contact information</legend>
        <div class="form-grid">
          <div><label for="first">First name <span class="req">*</span></label><input id="first" name="First Name" required autocomplete="given-name"></div>
          <div><label for="last">Last name <span class="req">*</span></label><input id="last" name="Last Name" required autocomplete="family-name"></div>
          <div><label for="phone">Phone <span class="req">*</span></label><input id="phone" name="Phone" type="tel" required autocomplete="tel" placeholder="(555) 555-5555"></div>
          <div><label for="email">Email <span class="req">*</span></label><input id="email" name="email" type="email" required autocomplete="email" placeholder="you@example.com"></div>
          <div class="full">
            <label>Best way to reach you</label>
            <div class="radio-row">
              <label><input type="radio" name="Preferred Contact" value="Call" checked> Call</label>
              <label><input type="radio" name="Preferred Contact" value="Text"> Text</label>
              <label><input type="radio" name="Preferred Contact" value="Email"> Email</label>
            </div>
          </div>
        </div>
      </fieldset>

      <fieldset>
        <legend>About the job</legend>
        <div class="form-grid">
          <div class="full">
            <label for="service">Type of job <span class="req">*</span></label>
            <select id="service" name="Type of Job" required>
              <option value="">Choose one…</option>
              {"".join(f"<option>{o}</option>" for o in service_opts)}
            </select>
          </div>
          <div><label for="date">Preferred date <span class="opt">(optional)</span></label><input id="date" name="Preferred Date" type="date"></div>
          <div>
            <label for="time">Preferred time <span class="opt">(optional)</span></label>
            <select id="time" name="Preferred Time">
              <option value="Flexible">Flexible</option>
              <option>Morning</option><option>Afternoon</option><option>Evening</option>
            </select>
          </div>
          <div><label for="pickup">Pickup address or town <span class="req">*</span></label><input id="pickup" name="Pickup Location" required placeholder="e.g. 123 Main St, Ewing NJ"></div>
          <div><label for="dropoff">Drop-off address or town <span class="opt">(if any)</span></label><input id="dropoff" name="Drop-off Location" placeholder="e.g. Princeton NJ"></div>
          <div>
            <label for="stairs">Stairs involved?</label>
            <select id="stairs" name="Stairs">
              <option>No stairs / ground floor</option>
              <option>Stairs at pickup</option>
              <option>Stairs at drop-off</option>
              <option>Stairs at both</option>
              <option>Elevator available</option>
            </select>
          </div>
          <div>
            <label for="help">Will you help load?</label>
            <select id="help" name="Customer Helping">
              <option>No, you guys handle it</option>
              <option>Yes, I can help</option>
            </select>
          </div>
          <div class="full">
            <label for="desc">Describe the job <span class="req">*</span></label>
            <textarea id="desc" name="Job Description" required placeholder="What needs to be moved? Roughly how many items and how big? Anything heavy or fragile? Any other details we should know?"></textarea>
            <p class="hint">Tip: the more detail you give, the more accurate your quote. Feel free to text photos to Ben or Lou too.</p>
          </div>
          <div class="full"><label for="heard">How did you hear about us? <span class="opt">(optional)</span></label><input id="heard" name="Heard About Us" placeholder="Facebook, a friend, Google…"></div>
        </div>
      </fieldset>

      <p class="form-error" id="form-error" role="alert" hidden>Please fill in the fields highlighted in red.</p>
      <button class="btn" type="submit">Send My Quote Request</button>
      <p class="form-note">Your info goes straight to us and is never shared or sold.</p>
    </form>

    <aside>
      <div class="side-card">
        <h3>Rather just call?</h3>
        <p>Talk to one of us directly. Calls and texts are both welcome.</p>
        <p style="margin:0">Ben: <a href="tel:{BEN[2]}">{BEN[1]}</a><br>Lou: <a href="tel:{LOU[2]}">{LOU[1]}</a></p>
      </div>
      <div class="side-card">
        <h3>What happens next</h3>
        <ul>
          <li>We review your request</li>
          <li>We reach out with a price, usually the same day</li>
          <li>You pick a time that works</li>
          <li>We show up and get it done</li>
        </ul>
      </div>
      <div class="side-card">
        <h3>Email us</h3>
        <p style="margin:0"><a href="mailto:{EMAIL}" style="word-break:break-all">{EMAIL}</a></p>
      </div>
    </aside>
  </div>
</section>"""

# ------------------------------------------------------------------ CONTACT
contact = f"""
<section class="page-hero">
  <div class="container">
    <span class="eyebrow">Contact</span>
    <h1>Get in touch</h1>
    <p>Questions, quotes, or a last-minute job? Call, text or email. You'll hear back from one of us directly.</p>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="grid grid-2 contact-cards">
      <div class="card"><div class="icon">📞</div><h3>Call or text Ben</h3><a class="big" href="tel:{BEN[2]}">{BEN[1]}</a></div>
      <div class="card"><div class="icon">📞</div><h3>Call or text Lou</h3><a class="big" href="tel:{LOU[2]}">{LOU[1]}</a></div>
      <div class="card"><div class="icon">✉️</div><h3>Email us</h3><a class="big" href="mailto:{EMAIL}" style="font-size:18px">{EMAIL}</a></div>
      <div class="card"><div class="icon fb">{FB_ICON}</div><h3>Follow us on Facebook</h3><a class="big" href="{FACEBOOK}" target="_blank" rel="noopener" style="font-size:18px">Two Guys and a Van &rarr;</a></div>
    </div>
    <div class="notice" style="margin-top:34px;display:flex;justify-content:space-between;align-items:center;gap:18px;flex-wrap:wrap">
      <span><strong>Want a price?</strong> The fastest way is our quote form. Tell us about the job and we'll get right back to you.</span>
      <a class="btn" href="booking.html">Get a Free Quote</a>
    </div>
  </div>
</section>

<section class="section section-alt" id="area">
  <div class="container split">
    <div>
      <span class="eyebrow">Service area</span>
      <h2 style="font-size:clamp(34px,4.4vw,52px)">Based in Ewing, NJ</h2>
      <p style="color:var(--muted)">We serve these towns and everywhere in between:</p>
      {towns_html()}
    </div>
    <iframe class="map-frame" title="Map of Ewing, New Jersey" loading="lazy" referrerpolicy="no-referrer-when-downgrade"
      src="https://www.google.com/maps?q=Ewing+Township,+NJ&amp;z=10&amp;output=embed"></iframe>
  </div>
</section>"""

# ------------------------------------------------------------------ THANK YOU / 404
thanks = f"""
<section class="thanks">
  <div class="container">
    <div class="check">✓</div>
    <h1 style="font-size:clamp(40px,6vw,64px)">Thanks! We got it.</h1>
    <p style="font-size:19px;color:var(--muted);max-width:600px;margin:0 auto 28px">Your request is on its way to us. Ben or Lou will reach out soon, usually the same day. Need us sooner? Give us a call.</p>
    <div class="btn-row" style="justify-content:center">
      <a class="btn" href="tel:{BEN[2]}">Call Ben: {BEN[1]}</a>
      <a class="btn btn-dark" href="index.html">Back to Home</a>
    </div>
  </div>
</section>"""

notfound = """
<section class="thanks">
  <div class="container">
    <h1 style="font-size:clamp(48px,8vw,96px)">404</h1>
    <p style="font-size:19px;color:var(--muted);margin-bottom:28px">Looks like this page took a wrong turn.</p>
    <a class="btn" href="index.html">Back to Home</a>
  </div>
</section>"""

PAGES = [
    ("index.html", "Two Guys and a Van | Moving, Hauling & Van Services in Ewing, NJ",
     "Two Guys and a Van: affordable, fast van services from Ewing, NJ. Furniture moves, small moves, pickups, deliveries, junk hauling and more across NJ and PA.", home),
    ("about.html", "About Us",
     "Meet Ben and Lou, the two local guys behind Two Guys and a Van in Ewing, NJ.", about),
    ("services.html", "Services",
     "Furniture moving, small moves, Marketplace pickups, dorm moves, junk removal, storage and more. If you need a van, Two Guys and a Van can help.", services),
    ("booking.html", "Booking & Pricing",
     "Get a free, upfront quote from Two Guys and a Van. Tell us about your job and we'll get back to you fast.", booking),
    ("contact.html", "Contact",
     "Contact Two Guys and a Van in Ewing, NJ. Call Ben at 201-961-5535 or Lou at 201-551-2718.", contact),
    ("thank-you.html", "Thank You", "Thanks for your quote request.", thanks),
    ("404.html", "Page Not Found", "Page not found.", notfound),
]

for fn, title, desc, body in PAGES:
    active = fn if fn in [h for h, _ in NAV] + ["booking.html"] else None
    html = page(fn, title, desc, body, active)
    if fn in ("thank-you.html", "404.html"):
        html = html.replace('<meta charset="utf-8">', '<meta charset="utf-8">\n<meta name="robots" content="noindex">')
    with open(os.path.join(OUT, fn), "w") as f:
        f.write(html)
    print("wrote", fn)
