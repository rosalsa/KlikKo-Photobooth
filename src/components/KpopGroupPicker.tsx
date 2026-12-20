import type { KpopGroup, Template } from '../lib/templates'
import { Icon } from './Icon'
import { StripCanvas } from './StripCanvas'

/** Pilih grup K-Pop dulu; frame milik grup itu baru tampil setelahnya. */
export function KpopGroupPicker({
  groups,
  templates,
  onPick,
  onBack,
}: {
  groups: KpopGroup[]
  templates: Template[]
  onPick: (g: KpopGroup) => void
  onBack: () => void
}) {
  return (
    <div className="kpop-picker">
      <div className="kpop-head">
        <button className="mini-btn" onClick={onBack}>
          <Icon name="back" size={15} /> Kembali
        </button>
        <h3>MAU FOTO BARENG SIAPA?</h3>
      </div>
      <div className="group-grid">
        {groups.map((g) => {
          const first = templates.find((t) => t.kpopGroup === g.id)
          const count = templates.filter((t) => t.kpopGroup === g.id).length
          return (
            <button key={g.id} className="group-card" onClick={() => onPick(g)} aria-label={`Pilih grup ${g.name}, ${count} frame`}>
              <div className="group-cover">
                {g.cover ? (
                  <img src={g.cover} alt="" loading="lazy" draggable={false} />
                ) : (
                  first && <StripCanvas template={first} photos={Array(first.slots).fill(null)} maxWidth={300} numbers={false} />
                )}
              </div>
              <span className="group-name">{g.name}</span>
              <span className="kpop-meta">{count} frame</span>
            </button>
          )
        })}
      </div>
    </div>
  )
}
