// Both the static illustration and the live canvas use this projection.
(() => {
  const {PI, sin, cos, abs} = Math
  const initial = -0.98, elevation = 0.59
  const halfWidth = 0.327, cells = 192, step = 4*PI/cells
  const period = 40000
  const width = 500, height = 356

  // As u advances by 2π, the transverse coordinate changes sign. The
  // pigment follows that identification too, including on the single edge.
  function ink(u, t) {
    const gold = 0.5 + 0.5 * Math.tanh(3.8 * (sin(u/2 + 1.37)*t - 0.45*sin(u - 0.83)))
    const strength = 0.74 + 0.26*abs(t)
    const channel = c => Math.round(255 + (c - 255)*strength)
    return 'rgb(' + channel(4 + 193*gold) + ',' + channel(102 + 16*gold) + ',' + channel(114 - 95*gold) + ')'
  }

  // Cache the inks on the material, so the grid and colours turn with it.
  const palette = new Map()
  function project(yaw, tilt, n, paint) {
    const up = sin(tilt), forward = cos(tilt)
    const radius = 155 / (up + halfWidth)
    function section(u) {
      const angle = u + yaw
      const x = cos(angle), y = sin(angle)
      const radial = halfWidth*cos(u/2), vertical = halfWidth*sin(u/2)
      const points = []
      for (let j = -n; j <= n; j++) {
        const r = 1 + radial*j/n, z = vertical*j/n
        const depth = r*y*forward + z*up
        const scale = radius / (1 - depth/10)
        points.push([250 + scale*r*x, 169 + scale*(r*y*up - z*forward)])
      }
      return points
    }

    // In each half-plane, rays meet the strip in order of azimuth.
    // Paint from back to front so the near fold hides the far threads.
    const back = -PI/2 - yaw
    for (const side of [1, -1]) {
      let u = back, a = section(u)
      const front = back + side*PI
      for (let i = Math.floor(side*back/step) + 1; ; i++) {
        const next = side*Math.min(i*step, side*front)
        const mid = section((u + next)/2), b = section(next)
        // Opposite offsets join after one revolution and repeat after two.
        const cell = ((side > 0 ? i-1 : -i) % cells + cells) % cells
        const key = n*cells + cell
        if (!palette.has(key)) {
          palette.set(key, a.map((_, j) => ink((cell + 0.5)*step, j/n - 1)))
        }
        paint(a, mid, b, palette.get(key), i % 2 === 0 && i*step <= side*front)
        if (next === front) break
        u = next
        a = b
      }
    }
  }

  if (typeof document === 'undefined') {
    // Supply the same starting view to figure.py without a browser.
    const patches = []
    project(initial, elevation, 8, (...patch) => patches.push(patch))
    console.log(JSON.stringify(patches))
    return
  }

  const button = document.querySelector('.drawing')
  const canvas = button.querySelector('canvas')
  const ctx = canvas.getContext('2d')
  if (!ctx) return

  let yaw = initial, tilt = elevation
  function draw() {
    const size = button.clientWidth
    const n = size < 150 ? 3 : size < 255 ? 5 : 8
    ctx.clearRect(0, 0, width, height)
    ctx.lineJoin = ctx.lineCap = 'round'
    project(yaw, tilt, n, (a, mid, b, colors, grid) => {
      ctx.beginPath()
      ctx.moveTo(...a[0])
      ctx.lineTo(...mid[0])
      ctx.lineTo(...b[0])
      ctx.lineTo(...b[2*n])
      ctx.lineTo(...mid[2*n])
      ctx.lineTo(...a[2*n])
      ctx.fillStyle = '#fff'
      ctx.fill()
      if (grid && n === 8) {
        ctx.beginPath()
        ctx.moveTo(...b[0])
        ctx.lineTo(...b[2*n])
        ctx.lineWidth = 0.75
        ctx.strokeStyle = '#bbc9c3'
        ctx.stroke()
      }
      for (let j = 0; j <= 2*n; j++) {
        ctx.beginPath()
        ctx.moveTo(...a[j])
        ctx.lineTo(...mid[j])
        ctx.lineTo(...b[j])
        ctx.strokeStyle = colors[j]
        ctx.lineWidth = (j === 0 || j === 2*n ? 2.5 : 1.5)*8/n
        ctx.stroke()
      }
    })
  }

  function resize() {
    // Supersample the fine engraved lines even on a low-density display.
    const scale = Math.min(3, Math.max(1, button.clientWidth*Math.max(2, devicePixelRatio)/width))
    canvas.width = Math.round(width*scale)
    canvas.height = Math.round(height*scale)
    ctx.scale(canvas.width/width, canvas.height/height)
    draw()
  }

  const reduced = matchMedia('(prefers-reduced-motion: reduce)')
  let paused = reduced.matches, hovering = false, visible = false
  let drag = null, moved = false, timer = 0, last = 0
  function tick(now) {
    if (!last) last = now
    if (now - last >= 1000/30 - 1) {
      yaw += (now - last)*2*PI/period
      last = now
      draw()
    }
    timer = requestAnimationFrame(tick)
  }
  function sync() {
    cancelAnimationFrame(timer)
    last = 0
    button.setAttribute('aria-pressed', String(paused))
    if (!paused && !hovering && !drag && visible && !document.hidden) {
      timer = requestAnimationFrame(tick)
    }
  }
  function turn(dx, dy) {
    yaw += dx
    tilt = Math.max(0.56, Math.min(1.35, tilt + dy))
    draw()
  }

  button.addEventListener('pointerenter', e => {
    hovering = e.pointerType === 'mouse'
    sync()
  })
  button.addEventListener('pointerleave', () => {
    hovering = false
    sync()
  })
  button.addEventListener('pointerdown', e => {
    if (!e.isPrimary || e.button !== 0) return
    button.setPointerCapture(e.pointerId)
    drag = e
    moved = false
    sync()
  })
  button.addEventListener('pointermove', e => {
    if (e.pointerId !== drag?.pointerId) return
    const dx = e.clientX - drag.clientX, dy = e.clientY - drag.clientY
    if (!moved && Math.hypot(dx, dy) < 3) return
    moved = true
    drag = e
    turn(dx*2*PI/button.clientWidth, dy*1.5/button.clientHeight)
  })
  button.addEventListener('lostpointercapture', e => {
    if (e.pointerId !== drag?.pointerId) return
    drag = null
    sync()
  })
  button.addEventListener('click', e => {
    if (moved && e.detail) return
    paused = !paused
    sync()
  })
  const keys = {
    ArrowLeft: [-PI/12, 0], ArrowRight: [PI/12, 0],
    ArrowDown: [0, 0.1], ArrowUp: [0, -0.1]
  }
  button.addEventListener('keydown', e => {
    if (keys[e.key]) {
      e.preventDefault()
      turn(...keys[e.key])
    }
  })
  reduced.addEventListener('change', () => {
    paused = reduced.matches
    sync()
  })
  document.addEventListener('visibilitychange', sync)
  new IntersectionObserver(([entry]) => {
    visible = entry.isIntersecting
    sync()
  }).observe(button)
  new ResizeObserver(resize).observe(button)
  resize()
  button.disabled = false
  sync()
})()
