import { useState } from 'react'
import type { Template } from '../lib/templates'
import { Icon } from './Icon'
import { StripCanvas } from './StripCanvas'

/** Daftar frame biasa (semua ukuran), bisa disaring per jumlah foto. Tampil setelah user memilih kartu "Frame Biasa". */
export function FrameStep({
  frames,
  currentId,
  onPick,
  onBack,
}: {
  frames: Template[]
  currentId: string | null
  onPick: (t: Template) => void
  onBack: () => void
}) {
  const [filter, setFilter] = useState<number | 'all'>('all')
  const sizes = [...new Set(frames.map((t) => t.slots))].sort((a, b) => a - b)
  const shown = filter === 'all' ? frames : frames.filter((t) => t.slots === filter)

  return (
    <div className="kpop-picker">
      <div className="kpop-head">
        <button className="mini-btn" onClick={onBack}>
          <Icon name="back" size={15} /> Kembali
        </button>
        <h3>PILIH FRAME</h3>
        <div className="frame-filter" role="group" aria-label="Jumlah foto">
          <button className={filter === 'all' ? 'active' : ''} aria-pressed={filter === 'all'} onClick={() => setFilter('all')}>
            Semua
          </button>
          {sizes.map((n) => (
            <button key={n} className={filter === n ? 'active' : ''} aria-pressed={filter === n} onClick={() => setFilter(n)}>
              {n} foto
            </button>
          ))}
        </div>
      </div>

      <div className="kpop-grid">
        {shown.map((t) => (
          <button
            key={t.id}
            className={`kpop-card ${currentId === t.id ? 'active' : ''}`}
            onClick={() => onPick(t)}
            aria-label={`Pilih ${t.name}, ${t.slots} foto`}
          >
            <div className="frame-thumb">
              <StripCanvas template={t} photos={Array(t.slots).fill(null)} maxWidth={300} numbers={false} />
            </div>
            <span className="kpop-name">{t.name}</span>
            <span className="kpop-meta">{t.slots} foto</span>
          </button>
        ))}
      </div>
    </div>
  )
}
