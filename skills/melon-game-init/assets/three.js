import * as THREE from 'three'

export function render() {
  const renderer = new THREE.WebGLRenderer({ antialias: true })
  const camera = new THREE.PerspectiveCamera(50, 1, 0.1, 10)
  camera.position.z = 3
  const scene = new THREE.Scene()
  const mesh = new THREE.Mesh(new THREE.IcosahedronGeometry(), new THREE.MeshNormalMaterial())
  scene.add(mesh)
  renderer.setSize(360, 360)
  return {
    canvas: renderer.domElement,
    draw(tick) {
      mesh.rotation.y = tick * 0.01
      renderer.render(scene, camera)
    },
    dispose() {
      mesh.geometry.dispose()
      mesh.material.dispose()
      renderer.dispose()
    },
  }
}
