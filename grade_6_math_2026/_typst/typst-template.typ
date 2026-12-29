#let accent = rgb("#2e6b47")
#let article(title: none, subtitle: none, kicker: none, short: none, doc) = {
  set page(
    paper: "a4",
    margin: (x: 2.3cm, top: 2.3cm, bottom: 2.2cm),
    header: context {
      if counter(page).get().first() > 1 {
        set text(font: "Fira Sans", size: 8.5pt, fill: luma(110))
        [#short #h(1fr) #kicker]
        v(-6pt)
        line(length: 100%, stroke: 0.4pt + luma(200))
      }
    },
    footer: context {
      set text(font: "Fira Sans", size: 8.5pt, fill: luma(90))
      line(length: 100%, stroke: 0.6pt + accent)
      v(-5pt)
      [Venu GVGK Raju #h(4pt) · #h(4pt) Farm Hill Learning #h(1fr) Page #counter(page).display() of #counter(page).final().first()]
    },
  )
  set text(font: "Crimson Text", size: 12pt, lang: "en", fill: rgb("#1f2328"))
  set par(leading: 0.62em, justify: false)
  show par: set block(spacing: 0.95em)
  show heading: set text(font: "Fira Sans", fill: accent)
  show heading.where(level: 1): it => block(above: 1.5em, below: 0.8em, breakable: false, text(size: 14.5pt, weight: "semibold", it.body))
  show heading.where(level: 2): it => block(above: 1.2em, below: 0.7em, breakable: false, text(size: 12pt, weight: "semibold", it.body))
  set list(indent: 0.4em)
  set enum(indent: 0.4em)
  show figure: set block(above: 1.1em, below: 1.2em, breakable: false)
  show figure.caption: it => text(font: "Fira Sans", size: 9pt, fill: luma(90), it.body)
  show quote.where(block: true): it => block(width: 100%, fill: rgb("#fdf6e8"), stroke: (left: 3pt + rgb("#c8681c")), inset: (x: 12pt, y: 10pt), radius: 3pt, breakable: false, it.body)
  show table: it => block(breakable: false, it)
  set table(stroke: 0.5pt + luma(190), inset: 6pt)

  block(width: 100%, fill: rgb("#eef4ef"), inset: (x: 16pt, y: 16pt), radius: 4pt, stroke: (left: 4pt + accent))[
    #set par(leading: 0.5em)
    #text(font: "Fira Sans", size: 8.5pt, fill: accent, weight: "semibold", tracking: 1pt, upper(kicker))
    #v(2pt)
    #text(font: "Fira Sans", size: 22pt, weight: "bold", fill: rgb("#1d3f2b"), title)
    #v(1pt)
    #text(size: 13pt, style: "italic", subtitle)
    #v(4pt)
    #text(font: "Fira Sans", size: 10pt)[Venu GVGK Raju · Farm Hill Learning]
  ]
  v(8pt)
  doc
}
