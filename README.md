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

<p align="center">
  <img alt="KiCad" src="https://img.shields.io/badge/KiCad-334C91?style=for-the-badge&logo=kicad&logoColor=white">
  <img alt="ngspice" src="https://img.shields.io/badge/ngspice-1B6852?style=for-the-badge">
  <img alt="Kotlin" src="https://img.shields.io/badge/Kotlin-57388A?style=for-the-badge&logo=kotlin&logoColor=white">
  <img alt="Jetpack Compose" src="https://img.shields.io/badge/Jetpack_Compose-235584?style=for-the-badge&logo=jetpackcompose&logoColor=white">
  <img alt="TypeScript" src="https://img.shields.io/badge/TypeScript-236196?style=for-the-badge&logo=typescript&logoColor=white">
  <img alt="Claude" src="https://img.shields.io/badge/Claude-8A4A38?style=for-the-badge&logo=claude&logoColor=white">
  <img alt="Codex" src="https://img.shields.io/badge/Codex-23354E?style=for-the-badge">
</p>

| Area | Stack |
| --- | --- |
| Circuit design and simulation | KiCad, ngspice, SPICE, 74LS logic. Learning PCB design with KiCad and ExpressPCB. |
| Electronics prototypes | ESP32, Arduino framework, PlatformIO, C and C++ |
| Android and mobile | Kotlin, Java, Android Studio, Android SDK, AndroidX, Jetpack Compose, Material 3, Gradle, Capacitor, React Native, Expo, Expo Router, Google Maps integration |
| Web and browser | HTML, CSS, JavaScript, TypeScript, React, Next.js, Vite, React Router, Tailwind CSS, Bootstrap, service workers, progressive web apps, Manifest V3 browser extensions |
| Backends and app data | Python, Node.js, Express, Fastify, FastAPI, Streamlit, Uvicorn, REST APIs, WebSockets, Socket.IO, PostgreSQL, PL/pgSQL, Supabase, Firebase, Firestore, SQLite, libSQL, IndexedDB |
| AI, vision, and scientific computing | Claude, Codex, Anthropic SDK, Gemini API, Vertex AI, MediaPipe, OpenCV, ONNX, TensorFlow Lite, scikit-learn, LightGBM, NumPy, pandas, SciPy |
| Graphics and maps | WebGL, Three.js, React Flow, Recharts, Motion, Leaflet, MapLibre GL JS, GeoPandas, Shapely, OSMnx, geemap, Google Earth Engine |
| Build, deployment, and testing | Git, GitHub Actions, GitHub Pages, Docker, Docker Compose, Vercel, Render, Cloudflare Workers, Wrangler, Playwright, Vitest, Jest, pytest |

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
