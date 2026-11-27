#let metadata = json("metadata.json")

#let make-fullname(obj) = {
	assert(type(obj) == dictionary, message: "obj must be dictionary type")
	assert(obj.keys().len() <= 3, message: "obj must have first-name key")

	let parts = ()

	for key in ("first-name", "middle-name", "last-name") {
		if key in obj.keys() {
			parts.push(obj.at(key))
		}
	}

	return parts.join(" ")
}

#let make-longdate(value) = {
	let kMonthTable = (
		"Januari", "Februari", "Maret", "April", "Mei", "Juni", "Juli", 
		"Agustus", "September", "Oktober", "November", "Desember"
	)
	let pattern = regex("^(\d{1,2})\-(\d{1,2})\-(\d{1,4})$")
	let parts = value.matches(pattern).first().captures
	parts.at(1) = kMonthTable.at(int(parts.at(1)) - 1)

	return parts.join(" ")
}