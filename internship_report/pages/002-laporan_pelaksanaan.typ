#import "../config.typ" : *
#import "../metadata.typ" : *
#import "../utils/strfmt.typ" : strfmt
#import "@preview/titleize:0.1.1": titlecase

#let document = metadata.document
#let student = metadata.student
#let others = metadata.others

#set page(
	paper: "a4",
	margin: kMargin,
	background: if kDebug == true { image("../slicing/002.pdf") }
)
#set align(center)
#set text(
	font: "Arial", 
	weight: "bold",
	size: 14pt,
	fill: kColor,
)
#set par(
	leading: 1em + 0.275pt,
)
#v(3pt)
#upper("laporan pelaksanaan kerja magang")
#strfmt(
	"({0} {1} {2})", 
	make-longdate(others.intership-organization.periode.start).replace(regex("\s\d{4}"), ""), 
	sym.dash, 
	make-longdate(others.intership-organization.periode.end))
#v(1em + 8.5pt)
#upper()[
	#text(size: 16pt, document.title) 
	#v(1pt)
	#image(
		"../../assets/images/logo-itpln.png",
		width: 4.5cm,
		height: 4.5cm,
	)
]
#text(weight: "regular")[
	#v(-0.475em)
	Diajukan guna memenuhi persyaratan mata kuliah Kerja Magang Program Studi Strata Satu #titlecase(student.faculty)\
	#v(0.375em)
	#titlecase("disusun oleh:") \
]
#upper()[
	#v(0.375em)
	#underline(make-fullname(student.name)) \
	#strfmt("nim : {0}", student.student-id) \ \
	#v(0.925em)
	#par(leading: 1.5em + 1.15pt)[
		#strfmt("program studi {0} {1}", student.degree, student.major) \
		#strfmt("fakultas {0}", student.faculty) \
		#others.institute.full-name \
		#document.city #document.date.match(regex("(\d{4})$")).captures.at(0)
	]
]