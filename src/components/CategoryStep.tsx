import type { Template } from '../lib/templates'
import { Icon } from './Icon'
import { StripCanvas } from './StripCanvas'

/** Langkah 1 (awal): dua kartu besar, Frame Biasa dan K-Pop Frame. Frame-nya baru tampil setelah salah satu dipilih. */
export function CategoryStep({
  frames,
  kpopTemplates,
  active,
  onBiasa,
  onKpop,
}: {
  frames: Template[]
  kpopTemplates: Template[]
  active: 'biasa' | 'kpop' | null
  onBiasa: () => void
  onKpop: () => void
}) {
  // contoh frame untuk banner: biasa = satu per jumlah foto, K-Pop = satu per grup
  const biasaSample = frames.filter((t, i, arr) => arr.findIndex((x) => x.slots === t.slots) === i).slice(0, 4)
  const kpopSample = kpopTemplates.filter((t, i, arr) => arr.findIndex((x) => x.kpopGroup === t.kpopGroup) === i).slice(0, 4)

  return (
    <div className="category-step">
      <button className={`kpop-banner biasa ${active === 'biasa' ? 'active' : ''}`} onClick={onBiasa} aria-label="Pilih frame biasa">
        <div className="kpop-banner-copy">
          <span className="size-mood">CLASSIC STRIPS</span>
          <h3>FRAME BIASA</h3>
          <p>Berbagai gaya frame untuk 1, 2, 3, 4, atau 6 foto.</p>
          <span className="size-go">
            Lihat frame <Icon name="arrow" size={16} />
          </span>
        </div>
        <div className="kpop-banner-stack" aria-hidden="true">
          {biasaSample.map((t, i) => (
            <div key={t.id} className={`kb kb${i}`}>
              <StripCanvas template={t} photos={Array(t.slots).fill(null)} maxWidth={240} numbers={false} />
            </div>
          ))}
        </div>
      </button>

      {kpopTemplates.length > 0 && (
        <button className={`kpop-banner ${active === 'kpop' ? 'active' : ''}`} onClick={onKpop} aria-label="Pilih K-Pop frame">
          <div className="kpop-banner-copy">
            <span className="size-mood">SPECIAL EDITION</span>
            <h3>K-POP FRAME</h3>
            <p>Foto bareng idol favoritmu!</p>
            <span className="size-go">
              Pilih grup <Icon name="arrow" size={16} />
            </span>
          </div>
          <div className="kpop-banner-stack" aria-hidden="true">
            {kpopSample.map((t, i) => (
              <div key={t.id} className={`kb kb${i}`}>
                <StripCanvas template={t} photos={Array(t.slots).fill(null)} maxWidth={240} numbers={false} />
              </div>
            ))}
          </div>
        </button>
      )}
    </div>
  )
}
