<p align="center">
  <a href="https://satvikpandurangi.github.io/satvikpandurangi/">
    <picture>
      <source media="(prefers-reduced-motion: reduce)" srcset="./assets/ece-header-still.png">
      <img src="./assets/ece-header.gif" width="1080" alt="Satvik Pandurangi · Open the interactive 3D processor">
    </picture>
  </a>
</p>

<p align="center">
  <a href="https://satvikpandurangi.github.io/satvikpandurangi/"><img alt="Rotate the processor in 3D" src="https://img.shields.io/badge/3D_PROCESSOR-146654?style=for-the-badge&logo=webgl&logoColor=white"></a>
  <a href="https://www.linkedin.com/in/satvik-pandurangi-702bba384"><img alt="LinkedIn" src="https://img.shields.io/badge/LINKEDIN-15528A?style=for-the-badge"></a>
  <a href="https://www.instagram.com/satvik_pandurangi/"><img alt="Instagram" src="https://img.shields.io/badge/INSTAGRAM-9C3857?style=for-the-badge&logo=instagram&logoColor=white"></a>
  <a href="mailto:satvikpandurangi07@gmail.com"><img alt="Send email" src="https://img.shields.io/badge/EMAIL-8A5923?style=for-the-badge&logo=gmail&logoColor=white"></a>
  <a href="https://github.com/satvikpandurangi?tab=repositories"><img alt="Browse all repositories" src="https://img.shields.io/badge/REPOSITORIES-4F4994?style=for-the-badge&logo=github&logoColor=white"></a>
</p>

<p align="center">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="./assets/ece-typing-still.png">
    <img src="./assets/ece-typing.gif" width="900" alt="Core electronics · Circuit simulation · Android development">
  </picture>
</p>

<a name="01--engineering-profile"></a>

## Circuits and software

```systemverilog
package satvik_notebook;
  localparam string STUDY = "Electronics and Communication Engineering";
  localparam string BASE  = "Hubballi, Karnataka, India";
  localparam string ROLE  = "ECE student building Android and web apps";

  localparam string REGULAR_TOOLS [0:3] = '{
    "KiCad", "ngspice", "Kotlin", "TypeScript"
  };

  localparam string LEARNING_PATH [0:2] = '{
    "Core electronics now", "VLSI fundamentals next", "Embedded systems later"
  };

  localparam string PROJECT_WORK [0:2] = '{
    "Circuit simulations", "Android apps", "Startup web projects"
  };

  localparam string PRACTICE = "Prototype an idea and check how it behaves.";
endpackage
```

In KiCad, I've traced a carry through a four-bit adder, sampled a sine wave, and watched a MOSFET switch a resistive load. My software projects tackle different constraints. **MiBand Navigator** fits turn-by-turn directions onto a small wearable display, and **Pocket Pathshala** keeps maths practice usable when the classroom loses internet access.

I'm currently studying semiconductor devices, digital logic, and PCB design. Alongside that, I use Claude and Codex to build Android apps and work on web projects for a startup. **VLSI comes next**, with embedded systems planned for later.

## Project showcase

<table>
  <tr>
    <td width="50%" valign="top">
      <h3><a href="https://github.com/satvikpandurangi/4bit-Ripple-Carry-Full-Adder-Simulation-Kicad">4-bit Ripple Carry Adder</a></h3>
      <p>Four cascaded 74LS full-adder stages. I traced how the carry moves through the circuit and verified <code>0101 + 0011 = 1000</code> in simulation.</p>
      <p><code>KiCad</code> <code>ngspice</code> <code>Digital logic</code></p>
      <p><a href="https://github.com/satvikpandurangi/4bit-Ripple-Carry-Full-Adder-Simulation-Kicad/blob/main/4bit_Adder_Schematic.png">Schematic</a> · <a href="https://github.com/satvikpandurangi/4bit-Ripple-Carry-Full-Adder-Simulation-Kicad/blob/main/4bit_Adder_Output.png">Waveform</a></p>
    </td>
    <td width="50%" valign="top">
      <h3><a href="https://github.com/satvikpandurangi/Pulse-Code-Modulation-Simulation-kicad">Pulse Code Modulation</a></h3>
      <p>A KiCad model of a sine wave becoming a <strong>3-bit digital signal</strong> through sample-and-hold, quantization, and encoding.</p>
      <p><code>KiCad</code> <code>ngspice</code> <code>Signals</code></p>
      <p><a href="https://github.com/satvikpandurangi/Pulse-Code-Modulation-Simulation-kicad/blob/main/PCM_Output.png">View waveforms</a></p>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h3><a href="https://github.com/satvikpandurangi/MOSFET-As-Switch-Kicad-Simulation">MOSFET as a Switch</a></h3>
      <p>A transient simulation of an N-channel MOSFET switching a resistive load in response to a pulsed gate input.</p>
      <p><code>KiCad</code> <code>ngspice</code> <code>Semiconductors</code></p>
      <p><a href="https://github.com/satvikpandurangi/MOSFET-As-Switch-Kicad-Simulation">Circuit and results</a></p>
    </td>
    <td width="50%" valign="top">
      <h3><a href="https://github.com/satvikpandurangi/MiBandNavigator">MiBand Navigator</a></h3>
      <p>A Kotlin app that turns Google Maps directions into dot-matrix arrows and compact alerts for older Xiaomi and Amazfit bands.</p>
      <p><code>Kotlin</code> <code>Jetpack Compose</code> <code>Wearables</code></p>
      <p><a href="https://github.com/satvikpandurangi/MiBandNavigator/releases/latest">Android release</a> · <a href="https://github.com/satvikpandurangi/MiBandNavigator/blob/master/Band_Notification_Preview.jpeg">Band display</a></p>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h3><a href="https://github.com/satvikpandurangi/PocketPathshala">Pocket Pathshala</a></h3>
      <p>Offline-first maths practice for shared phones, with a local classroom hub that helps teachers see where students are getting stuck.</p>
      <p><code>TypeScript</code> <code>Offline first</code></p>
      <p><a href="https://github.com/satvikpandurangi/PocketPathshala/blob/main/docs/design/interface-system-v1.png">See learner and teacher screens</a></p>
    </td>
    <td width="50%" valign="top">
      <h3><a href="https://github.com/satvikpandurangi/snap-vanish">Snap Vanish</a></h3>
      <p>A browser extension that uses on-device hand tracking and a microphone cue to trigger a GPU particle effect in video calls.</p>
      <p><code>JavaScript</code> <code>MediaPipe</code> <code>GPU rendering</code></p>
      <p><a href="https://github.com/satvikpandurangi/snap-vanish">Source and setup</a></p>
    </td>
  </tr>
</table>

<p align="center"><strong><a href="https://github.com/satvikpandurangi?tab=repositories">Explore the full project archive ↗</a></strong></p>

## Tools and technologies

### Electronics and PCB design

<p>
  <img alt="KiCad" src="https://img.shields.io/badge/KiCad-334C91?style=for-the-badge&amp;logo=kicad&amp;logoColor=white">
  <img alt="ngspice + SPICE" src="https://img.shields.io/badge/ngspice_%2B_SPICE-1B6852?style=for-the-badge">
  <img alt="74LS logic" src="https://img.shields.io/badge/74LS_logic-185D50?style=for-the-badge">
  <img alt="ExpressPCB (learning)" src="https://img.shields.io/badge/ExpressPCB_(learning)-795226?style=for-the-badge">
  <img alt="ESP32" src="https://img.shields.io/badge/ESP32-893D37?style=for-the-badge&amp;logo=espressif&amp;logoColor=white">
  <img alt="Arduino framework" src="https://img.shields.io/badge/Arduino_framework-116C71?style=for-the-badge&amp;logo=arduino&amp;logoColor=white">
  <img alt="PlatformIO" src="https://img.shields.io/badge/PlatformIO-185D50?style=for-the-badge&amp;logo=platformio&amp;logoColor=white">
  <img alt="C" src="https://img.shields.io/badge/C-185D50?style=for-the-badge&amp;logo=c&amp;logoColor=white">
  <img alt="C++" src="https://img.shields.io/badge/C%2B%2B-185D50?style=for-the-badge&amp;logo=cplusplus&amp;logoColor=white">
</p>

### Android and mobile

<p>
  <img alt="Kotlin" src="https://img.shields.io/badge/Kotlin-57388A?style=for-the-badge&amp;logo=kotlin&amp;logoColor=white">
  <img alt="Java" src="https://img.shields.io/badge/Java-304779?style=for-the-badge">
  <img alt="Android Studio" src="https://img.shields.io/badge/Android_Studio-1F654D?style=for-the-badge&amp;logo=androidstudio&amp;logoColor=white">
  <img alt="Android SDK + AndroidX" src="https://img.shields.io/badge/Android_SDK_%2B_AndroidX-304779?style=for-the-badge&amp;logo=android&amp;logoColor=white">
  <img alt="Jetpack Compose" src="https://img.shields.io/badge/Jetpack_Compose-235584?style=for-the-badge&amp;logo=jetpackcompose&amp;logoColor=white">
  <img alt="Material 3" src="https://img.shields.io/badge/Material_3-304779?style=for-the-badge&amp;logo=materialdesign&amp;logoColor=white">
  <img alt="Gradle" src="https://img.shields.io/badge/Gradle-304779?style=for-the-badge&amp;logo=gradle&amp;logoColor=white">
  <img alt="Capacitor" src="https://img.shields.io/badge/Capacitor-304779?style=for-the-badge&amp;logo=capacitor&amp;logoColor=white">
  <img alt="React Native" src="https://img.shields.io/badge/React_Native-304779?style=for-the-badge&amp;logo=react&amp;logoColor=white">
  <img alt="Expo + Expo Router" src="https://img.shields.io/badge/Expo_%2B_Expo_Router-304779?style=for-the-badge&amp;logo=expo&amp;logoColor=white">
  <img alt="Google Maps integration" src="https://img.shields.io/badge/Google_Maps_integration-304779?style=for-the-badge&amp;logo=googlemaps&amp;logoColor=white">
</p>

### Web and browser

<p>
  <img alt="HTML" src="https://img.shields.io/badge/HTML-A54737?style=for-the-badge&amp;logo=html5&amp;logoColor=white">
  <img alt="CSS" src="https://img.shields.io/badge/CSS-454E95?style=for-the-badge&amp;logo=css&amp;logoColor=white">
  <img alt="JavaScript" src="https://img.shields.io/badge/JavaScript-765400?style=for-the-badge&amp;logo=javascript&amp;logoColor=white">
  <img alt="TypeScript" src="https://img.shields.io/badge/TypeScript-236196?style=for-the-badge&amp;logo=typescript&amp;logoColor=white">
  <img alt="React" src="https://img.shields.io/badge/React-264D78?style=for-the-badge&amp;logo=react&amp;logoColor=white">
  <img alt="Next.js" src="https://img.shields.io/badge/Next.js-293344?style=for-the-badge&amp;logo=nextdotjs&amp;logoColor=white">
  <img alt="Vite" src="https://img.shields.io/badge/Vite-53468D?style=for-the-badge&amp;logo=vite&amp;logoColor=white">
  <img alt="React Router" src="https://img.shields.io/badge/React_Router-264D78?style=for-the-badge&amp;logo=reactrouter&amp;logoColor=white">
  <img alt="Tailwind CSS" src="https://img.shields.io/badge/Tailwind_CSS-246473?style=for-the-badge&amp;logo=tailwindcss&amp;logoColor=white">
  <img alt="Bootstrap" src="https://img.shields.io/badge/Bootstrap-5C4093?style=for-the-badge&amp;logo=bootstrap&amp;logoColor=white">
  <img alt="PWA + service workers" src="https://img.shields.io/badge/PWA_%2B_service_workers-264D78?style=for-the-badge&amp;logo=pwa&amp;logoColor=white">
  <img alt="Manifest V3 browser extensions" src="https://img.shields.io/badge/Manifest_V3_browser_extensions-264D78?style=for-the-badge&amp;logo=googlechrome&amp;logoColor=white">
</p>

### APIs and storage

<p>
  <img alt="Python" src="https://img.shields.io/badge/Python-2A5684?style=for-the-badge&amp;logo=python&amp;logoColor=white">
  <img alt="Node.js" src="https://img.shields.io/badge/Node.js-2C6743?style=for-the-badge&amp;logo=nodedotjs&amp;logoColor=white">
  <img alt="Express" src="https://img.shields.io/badge/Express-225561?style=for-the-badge&amp;logo=express&amp;logoColor=white">
  <img alt="Fastify" src="https://img.shields.io/badge/Fastify-225561?style=for-the-badge&amp;logo=fastify&amp;logoColor=white">
  <img alt="FastAPI + Uvicorn" src="https://img.shields.io/badge/FastAPI_%2B_Uvicorn-17665D?style=for-the-badge&amp;logo=fastapi&amp;logoColor=white">
  <img alt="Streamlit" src="https://img.shields.io/badge/Streamlit-88414F?style=for-the-badge&amp;logo=streamlit&amp;logoColor=white">
  <img alt="REST APIs" src="https://img.shields.io/badge/REST_APIs-225561?style=for-the-badge">
  <img alt="WebSockets + Socket.IO" src="https://img.shields.io/badge/WebSockets_%2B_Socket.IO-225561?style=for-the-badge&amp;logo=socketdotio&amp;logoColor=white">
  <img alt="PostgreSQL + PL/pgSQL" src="https://img.shields.io/badge/PostgreSQL_%2B_PL%2FpgSQL-2C5680?style=for-the-badge&amp;logo=postgresql&amp;logoColor=white">
  <img alt="Supabase" src="https://img.shields.io/badge/Supabase-25634C?style=for-the-badge&amp;logo=supabase&amp;logoColor=white">
  <img alt="Firebase + Firestore" src="https://img.shields.io/badge/Firebase_%2B_Firestore-795322?style=for-the-badge&amp;logo=firebase&amp;logoColor=white">
  <img alt="SQLite + libSQL" src="https://img.shields.io/badge/SQLite_%2B_libSQL-225561?style=for-the-badge&amp;logo=sqlite&amp;logoColor=white">
  <img alt="IndexedDB" src="https://img.shields.io/badge/IndexedDB-225561?style=for-the-badge">
</p>

### AI and data science

<p>
  <img alt="Claude" src="https://img.shields.io/badge/Claude-8A4A38?style=for-the-badge&amp;logo=claude&amp;logoColor=white">
  <img alt="Codex" src="https://img.shields.io/badge/Codex-23354E?style=for-the-badge">
  <img alt="Anthropic SDK" src="https://img.shields.io/badge/Anthropic_SDK-704D37?style=for-the-badge&amp;logo=anthropic&amp;logoColor=white">
  <img alt="Gemini API" src="https://img.shields.io/badge/Gemini_API-3B5490?style=for-the-badge&amp;logo=googlegemini&amp;logoColor=white">
  <img alt="Vertex AI" src="https://img.shields.io/badge/Vertex_AI-3B5490?style=for-the-badge&amp;logo=googlecloud&amp;logoColor=white">
  <img alt="MediaPipe" src="https://img.shields.io/badge/MediaPipe-704D37?style=for-the-badge">
  <img alt="OpenCV" src="https://img.shields.io/badge/OpenCV-704D37?style=for-the-badge&amp;logo=opencv&amp;logoColor=white">
  <img alt="ONNX" src="https://img.shields.io/badge/ONNX-704D37?style=for-the-badge&amp;logo=onnx&amp;logoColor=white">
  <img alt="TensorFlow Lite" src="https://img.shields.io/badge/TensorFlow_Lite-80531F?style=for-the-badge&amp;logo=tensorflow&amp;logoColor=white">
  <img alt="scikit-learn + LightGBM" src="https://img.shields.io/badge/scikit--learn_%2B_LightGBM-704D37?style=for-the-badge&amp;logo=scikitlearn&amp;logoColor=white">
  <img alt="NumPy + pandas + SciPy" src="https://img.shields.io/badge/NumPy_%2B_pandas_%2B_SciPy-334F77?style=for-the-badge&amp;logo=numpy&amp;logoColor=white">
</p>

### Graphics and geospatial

<p>
  <img alt="WebGL + Three.js" src="https://img.shields.io/badge/WebGL_%2B_Three.js-504574?style=for-the-badge&amp;logo=threedotjs&amp;logoColor=white">
  <img alt="React Flow" src="https://img.shields.io/badge/React_Flow-504574?style=for-the-badge">
  <img alt="Recharts" src="https://img.shields.io/badge/Recharts-504574?style=for-the-badge">
  <img alt="Motion" src="https://img.shields.io/badge/Motion-504574?style=for-the-badge">
  <img alt="Leaflet" src="https://img.shields.io/badge/Leaflet-286342?style=for-the-badge&amp;logo=leaflet&amp;logoColor=white">
  <img alt="MapLibre GL JS" src="https://img.shields.io/badge/MapLibre_GL_JS-504574?style=for-the-badge&amp;logo=maplibre&amp;logoColor=white">
  <img alt="GeoPandas + Shapely" src="https://img.shields.io/badge/GeoPandas_%2B_Shapely-504574?style=for-the-badge">
  <img alt="OSMnx + geemap" src="https://img.shields.io/badge/OSMnx_%2B_geemap-504574?style=for-the-badge">
  <img alt="Google Earth Engine" src="https://img.shields.io/badge/Google_Earth_Engine-315575?style=for-the-badge&amp;logo=googleearth&amp;logoColor=white">
</p>

### Build, deployment, and testing

<p>
  <img alt="Git" src="https://img.shields.io/badge/Git-894238?style=for-the-badge&amp;logo=git&amp;logoColor=white">
  <img alt="GitHub Actions" src="https://img.shields.io/badge/GitHub_Actions-344A63?style=for-the-badge&amp;logo=githubactions&amp;logoColor=white">
  <img alt="GitHub Pages" src="https://img.shields.io/badge/GitHub_Pages-344A63?style=for-the-badge&amp;logo=github&amp;logoColor=white">
  <img alt="Docker + Docker Compose" src="https://img.shields.io/badge/Docker_%2B_Docker_Compose-245F87?style=for-the-badge&amp;logo=docker&amp;logoColor=white">
  <img alt="Vercel" src="https://img.shields.io/badge/Vercel-293344?style=for-the-badge&amp;logo=vercel&amp;logoColor=white">
  <img alt="Render" src="https://img.shields.io/badge/Render-344A63?style=for-the-badge&amp;logo=render&amp;logoColor=white">
  <img alt="Cloudflare Workers + Wrangler" src="https://img.shields.io/badge/Cloudflare_Workers_%2B_Wrangler-875029?style=for-the-badge&amp;logo=cloudflareworkers&amp;logoColor=white">
  <img alt="Playwright" src="https://img.shields.io/badge/Playwright-344A63?style=for-the-badge">
  <img alt="Vitest + Jest" src="https://img.shields.io/badge/Vitest_%2B_Jest-4F6030?style=for-the-badge&amp;logo=vitest&amp;logoColor=white">
  <img alt="pytest" src="https://img.shields.io/badge/pytest-344A63?style=for-the-badge&amp;logo=pytest&amp;logoColor=white">
</p>

<details>
<summary><strong>More libraries, integrations, and build tools</strong></summary>

- **Platform and build files** · Swift and Swift Package Manager, CMake, Make, PowerShell, shell, Windows batch, Go templates, Mako, Procfiles
- **Build and package tooling** · npm, pnpm, Bun, Turborepo, esbuild, tsx, PostCSS, Autoprefixer, ESLint, Oxlint, Prettier, Ruff
- **Mobile APIs and UI** · NotificationListenerService, AndroidX AppCompat, Lifecycle and SplashScreen, Expo Speech, React Native Web, AsyncStorage
- **Components, state, and forms** · Radix UI, Base UI, shadcn/ui, Lucide, Fontsource, TanStack Query, Zustand, React Hook Form, Zod, Pydantic, Pydantic Settings
- **Database and storage libraries** · SQLAlchemy, Alembic, pgvector, PGlite, aiosqlite, sql.js, Dexie, psycopg, node-postgres
- **Auth and network libraries** · bcryptjs, JSON Web Tokens, Helmet, CORS, Express rate limiting, Multer, DOMPurify, Svix, Google Drive API, Requests, HTTPX, python-socketio
- **Documents, QR, and media** · PDF.js, pdf-lib, ReportLab, SheetJS, Tesseract.js, pytesseract, jsQR, html5-qrcode, QRCode, react-markdown, KaTeX, Pillow, PyAV
- **Scientific and system libraries** · xarray, netCDF4, PyArrow, Matplotlib, psutil, mss, pywin32
- **Testing and accessibility** · axe-core, Supertest, Puppeteer, JUnit, Espresso, AndroidX Test Runner, Compose UI Test, React Native Testing Library, pytest-cov, pytest-mock, fake-indexeddb

</details>

## Contribution map

<p align="center">
  <a href="https://github.com/satvikpandurangi#js-contribution-activity">
    <img src="./assets/contribution-board.svg" width="1080" alt="Isometric view of 36 weeks of GitHub contributions. Each block represents one day.">
  </a>
</p>

[![ashy](https://ashyftw.pages.dev/v1/embed/satvikpandurangi07.svg)](https://ashyftw.pages.dev/u/satvikpandurangi07)

## GitHub activity

<p align="center">
  <img src="./assets/development-telemetry.svg" width="1080" alt="GitHub contributions, active days, longest streak, weekly activity, and public repository language counts.">
</p>

<p align="center"><sub>Charts use GitHub's contribution calendar and public repository data. <a href="https://github.com/satvikpandurangi/satvikpandurangi/actions/workflows/profile-activity.yml">The daily refresh runs on GitHub Actions.</a></sub></p>

## Get in touch

<p align="center">I'm open to collaborating on circuit simulation, PCB design, and projects that bring hardware and software together.</p>

<p align="center">
  <a href="https://www.linkedin.com/in/satvik-pandurangi-702bba384"><img alt="Connect on LinkedIn" src="https://img.shields.io/badge/CONNECT_ON_LINKEDIN-15528A?style=for-the-badge"></a>
  <a href="mailto:satvikpandurangi07@gmail.com"><img alt="Send email" src="https://img.shields.io/badge/SEND_EMAIL-8A5923?style=for-the-badge&logo=gmail&logoColor=white"></a>
</p>

<p align="center"><a href="https://www.instagram.com/satvik_pandurangi/">Instagram</a> · <a href="https://www.pinterest.com/satvikpandurangi/">Pinterest</a></p>
