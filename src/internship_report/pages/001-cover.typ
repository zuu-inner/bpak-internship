#import "../config.typ" : *
#import "../metadata.typ": *
#import "../utils/strfmt.typ" : strfmt

#let document = metadata.document
#let student = metadata.student
#let others = metadata.others

#set page(
	paper: "a4",
	margin: kMargin,
	background: if kDebug == true { image("../slicing/001.pdf") }
)
#set align(center)
#set text(
	font: "Arial", 
	weight: "bold",
	size: 14pt,
	fill: kColor,
)
#set par(
	leading: 1em + 1pt,
)
#image(
	"../../assets/images/logo-itpln.png",
	width: 4.5cm,
	height: 4.5cm,
	scaling: "smooth"
)
#v(1pt)
#upper()[
	laporan kerja magang \
	#v(2.5em + 3.25pt)
	#par(leading: 1.15em)[ #text(size: 16pt, document.title) \ ]
	#v(3em + 0.5pt)
	#text(weight: "regular", "disusun oleh:") \
	#v(5.5pt)
	#underline(make-fullname(student.name)) \
	#v(0.375em)
	#strfmt("nim : {0}", student.student-id)
	#v(8em)
	#par(leading: 1.5em + 1.25pt)[
		#strfmt("program studi {0} {1}", student.degree, student.major) \
		#strfmt("fakultas {0}", student.faculty) \
		#others.institute.full-name \
		#document.city #document.date.match(regex("(\d{4})$")).captures.at(0)
	]
]