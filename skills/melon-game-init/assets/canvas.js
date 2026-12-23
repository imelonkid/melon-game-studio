export function render() {
  const canvas = document.createElement('canvas')
  const ctx = canvas.getContext('2d')
  return {
    canvas,
    draw(tick) {
      ctx.fillStyle = '#151933'
      ctx.fillRect(0, 0, canvas.width, canvas.height)
      ctx.fillStyle = '#56eac1'
      ctx.fillRect(140 + Math.sin(tick / 45) * 100, 65, 20, 20)
    },
    dispose() {},
  }
}
