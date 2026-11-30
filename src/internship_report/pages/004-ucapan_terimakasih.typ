#import "../config.typ" : *
#import "../metadata.typ" : *
#import "../utils/strfmt.typ" : strfmt
#import "@preview/titleize:0.1.1": titlecase, string-to-titlecase

#let document = metadata.document
#let student = metadata.student
#let others = metadata.others
#let supervisor = metadata.supervisor

#set page(
	paper: "a4",
	margin: kMargin,
	background: if kDebug == true { image("../slicing/004.pdf") }
)
#set text(
	font: "Arial", 
	weight: "bold",
	size: 12pt,
	fill: kColor
)
#set par(
	spacing: 8pt, 
	leading: 7.25pt,
	justify: true
)
#show heading.where(level: 1) : set block(
	above: 18pt, 
	below: 12pt
)
#set align(left)
#show heading.where(level: 1): set text(size: 14pt)
#show heading.where(level: 1): it => {upper(it.body)}
#v(1em + 1pt)
#align(center)[= ucapan terimakasih]
#v(4.4pt)
#text(weight: "regular", "Dengan ini saya menyampaikan penghargaan dan ucapan terimakasih yang sebesar-besarnya kepada yang terhormat:") 
#v(0.5em + 1.75pt)
#text(weight: "bold")[
	#align(center, for e in supervisor {
		[
			#strfmt("{0} Selaku {1}", 
			strfmt(
				"{0}, {1}", 
				make-fullname(e.name),
				e.suffixes.join(", ")
			), 
			string-to-titlecase((e.role))) 
			#v(7.25pt) 
		]
	})
]
#text(weight: "regular")[
	Atas segala petunjuk, arahan, dan bimbingan yang diberikan selama pelaksanaan kerja magang, penulis menyampaikan terima kasih kepada:
	+	Dekan Fakultas Telematika Energi dan Kepala Program Studi Teknik Informatika, atas dukungan akademik dan administratif yang diberikan.
	+	Manajer Bagian Pengembangan Akademik (BPAK) Institut Teknologi PLN beserta jajaran, atas kesempatan, izin, dan fasilitas yang diberikan selama pelaksanaan kerja magang.
	+	Seluruh staf BPAK, atas bimbingan teknis serta kerja sama selama proses perancangan UI/UX website LPPM.
	+	Seluruh pihak yang telah membantu memberikan data, masukan, dan dukungan dalam penyelesaian laporan ini.
	Penulis juga menyampaikan terima kasih kepada #titlecase(others.intership-organization.full-name) #titlecase(others.institute.full-name) yang telah mengizinkan pelaksanaan kerja magang. \
	#v(1fr)
	#align(right, 
	grid(
		rows: (1em, 8em, 2em + 0.125pt, auto),
		align: center,
		grid.cell(inset: (top: 1em))[#strfmt(
			"{0}, {1}", 
			string-to-titlecase(document.city), 
			make-longdate(document.date)
		)], 
		[],
		[#text(weight: "bold", titlecase(make-fullname(student.name)))],
		[#text(weight: "bold", titlecase(student.student-id))]
	)) 
	#v(5em)
]