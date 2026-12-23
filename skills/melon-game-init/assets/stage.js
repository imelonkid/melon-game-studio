import { render } from './render.js'

// Replace the demo renderer with your game's simulation and input lifecycle.
export function createStage() {
  const view = render()
  const { canvas } = view
  let frame
  let tick = 0
  function draw() {
    view.draw(++tick)
    frame = requestAnimationFrame(draw)
  }
  function pause() {
    cancelAnimationFrame(frame)
  }
  return {
    mount({ locale = 'zh', muted = true } = {}) {
      document.body.append(canvas)
      this.locale(locale)
      this.mute(muted)
      this.resume()
    },
    locale(value) { document.documentElement.lang = value },
    mute(value) { canvas.dataset.muted = String(value) },
    pause,
    resume() { pause(); draw() },
    destroy() { pause(); view.dispose(); canvas.remove() },
  }
}
