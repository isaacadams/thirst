// Runs the game (thirst.wasm, built from web.blood) in this page: sends it keys and the time,
// shows its picture, and keeps its save in localStorage.

const DREW = 1, SAVE = 2, ERASE = 4, QUIT = 8, BROKEN = 16
const PRESS = 1, REPEAT = 2, RELEASE = 3
const GAME = 'thirst.save', SETTINGS = 'thirst.settings'
const KEYS = {
  ArrowLeft: 57350, ArrowRight: 57351, ArrowUp: 57352, ArrowDown: 57353,
  Enter: 13, Escape: 27, Tab: 9,
}
// The game needs 70 by 22 letters, each 8 by 16 pixels.
const MIN_COLS = 70, MIN_ROWS = 22, MAX_COLS = 240, MAX_ROWS = 90

const stage = document.getElementById('stage')
const canvas = document.getElementById('screen')
const message = document.getElementById('message')
const ctx = canvas.getContext('2d', { alpha: false })

let game, page
let cols = 0, rows = 0, picture = 0, pictureSize = 0
let stopped = false

// The browser may refuse storage, for example in private windows. The game still works then.
const store = {
  get(key) { try { return localStorage.getItem(key) ?? '' } catch { return '' } },
  set(key, value) { try { localStorage.setItem(key, value) } catch {} },
  remove(key) { try { localStorage.removeItem(key) } catch {} },
}

const nanoseconds = () => BigInt(Math.round(performance.now() * 1e6))

function open() {
  const save = new TextEncoder().encode(store.get(GAME))
  const [fps, view] = store.get(SETTINGS).split(' ')
  let at = 0
  if (save.length) {
    at = game.blood_alloc(save.length, 16) >>> 0
    new Uint8Array(game.memory.buffer, at, save.length).set(save)
  }
  page = game.web_open(nanoseconds(), BigInt(Date.now()), Number(fps) || 60, view !== 'close', at, save.length)
  if (at) game.blood_free(at, save.length)
}

function keep(leaving) {
  for (let room = 1 << 18; ;) {
    const at = game.blood_alloc(room, 16) >>> 0
    if (!at) return
    const length = game.web_save(page, leaving, at, room) >>> 0
    const text = length && length <= room ? new TextDecoder().decode(new Uint8Array(game.memory.buffer, at, length)) : ''
    game.blood_free(at, room)
    if (text) store.set(GAME, text)
    if (length <= room) return
    room = length
  }
}

function keepSettings() {
  const packed = game.web_settings(page)
  store.set(SETTINGS, `${packed & 255} ${packed & 256 ? 'far' : 'close'}`)
}

// Fills the stage with whole letters, at a whole number of screen pixels each if they stay readable.
function fit() {
  const dpr = window.devicePixelRatio || 1
  const w = stage.clientWidth * dpr, h = stage.clientHeight * dpr
  if (!w || !h) return
  let scale = Math.floor(Math.min(w / (8 * 84), h / (16 * 26)))
  if (scale * 16 / dpr < 12) scale = Math.min(w / (8 * MIN_COLS), h / (16 * MIN_ROWS))
  const clamp = (n, low, high) => Math.max(low, Math.min(high, Math.floor(n + 1e-6)))
  const c = clamp(w / (8 * scale), MIN_COLS, MAX_COLS), r = clamp(h / (16 * scale), MIN_ROWS, MAX_ROWS)
  canvas.style.width = `${c * 8 * scale / dpr}px`
  canvas.style.height = `${r * 16 * scale / dpr}px`
  if (c === cols && r === rows) return
  if (picture) game.blood_free(picture, pictureSize)
  cols = c
  rows = r
  pictureSize = cols * 8 * rows * 16 * 4
  picture = game.blood_alloc(pictureSize, 16) >>> 0
  if (!picture) throw Error('out of memory')
  canvas.width = cols * 8
  canvas.height = rows * 16
}

function frame() {
  if (stopped) return
  requestAnimationFrame(frame)
  guard(() => {
    const said = game.web_frame(page, nanoseconds(), BigInt(Math.floor(Date.now() / 1000)), cols, rows, picture, pictureSize / 4)
    if (said & BROKEN) {
      store.set(`${GAME}.unreadable`, store.get(GAME))
      store.remove(GAME)
    }
    if (said & ERASE) store.remove(GAME)
    if (said & SAVE) keep(false)
    if (said & DREW) {
      const pixels = new Uint8ClampedArray(game.memory.buffer, picture, pictureSize)
      ctx.putImageData(new ImageData(pixels, canvas.width, canvas.height), 0, 0)
    }
  })
}

function key(code, kind) {
  if (stopped || !page) return
  guard(() => {
    const said = game.web_key(page, code, kind)
    if (kind === PRESS) keepSettings()
    if (said & QUIT) {
      keep(true)
      game.web_close(page)
      open()
    }
  })
}

// A crash leaves the last save alone, so reloading picks up from there.
function guard(run) {
  try { run() } catch (error) {
    stopped = true
    console.error(error)
    fail('The game crashed. Reload the page to carry on from your last save.')
  }
}

function fail(text) {
  message.textContent = text
  message.hidden = false
  canvas.hidden = true
}

function codeOf(event) {
  if (event.ctrlKey || event.metaKey || event.altKey) return 0
  if (KEYS[event.key]) return KEYS[event.key]
  const letter = event.key.toLowerCase()
  return /^[a-z0-9 ]$/.test(letter) ? letter.charCodeAt(0) : 0
}

function listen() {
  // Which code each key sent, so letting go of Shift first can't leave you walking.
  const down = new Map()
  addEventListener('keydown', event => {
    if (event.target instanceof HTMLAnchorElement && (event.key === 'Enter' || event.key === 'Tab')) return
    const code = codeOf(event)
    if (!code) return
    event.preventDefault()
    down.set(event.code, code)
    key(code, event.repeat ? REPEAT : PRESS)
  })
  addEventListener('keyup', event => {
    const code = down.get(event.code)
    down.delete(event.code)
    if (code) key(code, RELEASE)
  })
  for (const button of document.querySelectorAll('#touch button')) {
    const code = Number(button.dataset.code)
    button.addEventListener('pointerdown', event => {
      event.preventDefault()
      button.setPointerCapture(event.pointerId)
      button.classList.add('on')
      key(code, PRESS)
    })
    button.addEventListener('lostpointercapture', () => {
      button.classList.remove('on')
      key(code, RELEASE)
    })
    button.addEventListener('contextmenu', event => event.preventDefault())
  }
  addEventListener('blur', () => {
    down.clear()
    if (!stopped) guard(() => game.web_blur(page))
  })
  const leave = () => { if (!stopped) guard(() => keep(true)) }
  addEventListener('pagehide', leave)
  document.addEventListener('visibilitychange', () => { if (document.hidden) leave() })
  new ResizeObserver(() => { if (!stopped) guard(fit) }).observe(stage)
}

try {
  const reply = await fetch('thirst.wasm')
  if (!reply.ok) throw Error(`thirst.wasm: ${reply.status}`)
  game = (await WebAssembly.instantiate(await reply.arrayBuffer(), {})).instance.exports
  game.__wasm_call_ctors?.()
  open()
  message.hidden = true
  canvas.hidden = false
  fit()
  listen()
  canvas.focus()
  frame()
} catch (error) {
  stopped = true
  console.error(error)
  fail('The game couldn\'t start. It needs an up-to-date browser with WebAssembly.')
}
