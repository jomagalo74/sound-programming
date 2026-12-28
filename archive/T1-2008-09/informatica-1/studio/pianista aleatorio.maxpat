{
	"patcher" : 	{
		"fileversion" : 1,
		"rect" : [ 46.0, 44.0, 1024.0, 705.0 ],
		"bglocked" : 0,
		"defrect" : [ 46.0, 44.0, 1024.0, 705.0 ],
		"openrect" : [ 0.0, 0.0, 0.0, 0.0 ],
		"openinpresentation" : 0,
		"default_fontsize" : 12.0,
		"default_fontface" : 0,
		"default_fontname" : "Arial",
		"gridonopen" : 0,
		"gridsize" : [ 15.0, 15.0 ],
		"gridsnaponopen" : 0,
		"toolbarvisible" : 1,
		"boxanimatetime" : 200,
		"imprint" : 0,
		"boxes" : [ 			{
				"box" : 				{
					"maxclass" : "ezdac~",
					"numinlets" : 2,
					"numoutlets" : 0,
					"id" : "obj-53",
					"patching_rect" : [ 731.0, 211.0, 45.0, 45.0 ]
				}

			}
, 			{
				"box" : 				{
					"maxclass" : "newobj",
					"text" : "random 20",
					"fontsize" : 9.0,
					"numinlets" : 2,
					"numoutlets" : 1,
					"fontname" : "Arial",
					"id" : "obj-1",
					"patching_rect" : [ 64.0, 48.0, 58.0, 17.0 ],
					"outlettype" : [ "int" ]
				}

			}
, 			{
				"box" : 				{
					"maxclass" : "newobj",
					"text" : "metro 1000",
					"fontsize" : 9.0,
					"numinlets" : 2,
					"numoutlets" : 1,
					"fontname" : "Arial",
					"id" : "obj-2",
					"patching_rect" : [ 131.0, 29.0, 64.0, 17.0 ],
					"outlettype" : [ "bang" ]
				}

			}
, 			{
				"box" : 				{
					"maxclass" : "preset",
					"spacing" : 2,
					"bubblesize" : 8,
					"numinlets" : 1,
					"margin" : 4,
					"numoutlets" : 4,
					"id" : "obj-3",
					"patching_rect" : [ 71.0, 75.0, 148.0, 29.0 ],
					"outlettype" : [ "preset", "int", "preset", "int" ],
					"preset_data" : [ 						{
							"number" : 1,
							"data" : [ 5, "obj-47", "kslider", "int", 185, 5, "obj-46", "number", "int", 185, 5, "obj-45", "number", "int", 74, 5, "obj-44", "number", "int", 362, 5, "obj-42", "number", "int", 190, 5, "obj-39", "number", "int", 194, 5, "obj-36", "number", "int", 69, 5, "obj-30", "number", "int", 185, 5, "obj-26", "number", "int", 37, 5, "obj-25", "number", "int", 177, 5, "obj-22", "number", "int", 74, 5, "obj-19", "number", "int", 235, 5, "obj-18", "number", "int", 20, 5, "obj-13", "number", "int", 492, 5, "obj-12", "number", "int", 63, 5, "obj-9", "number", "int", 208 ]
						}
, 						{
							"number" : 2,
							"data" : [ 5, "obj-47", "kslider", "int", 72, 5, "obj-46", "number", "int", 72, 5, "obj-45", "number", "int", 132, 5, "obj-44", "number", "int", 504, 5, "obj-42", "number", "int", 82, 5, "obj-39", "number", "int", 79, 5, "obj-36", "number", "int", 69, 5, "obj-30", "number", "int", 72, 5, "obj-26", "number", "int", 37, 5, "obj-25", "number", "int", 59, 5, "obj-22", "number", "int", 132, 5, "obj-19", "number", "int", 235, 5, "obj-18", "number", "int", 20, 5, "obj-13", "number", "int", 492, 5, "obj-12", "number", "int", 63, 5, "obj-9", "number", "int", 208 ]
						}
, 						{
							"number" : 3,
							"data" : [ 5, "obj-47", "kslider", "int", 92, 5, "obj-46", "number", "int", 92, 5, "obj-45", "number", "int", 152, 5, "obj-44", "number", "int", 111, 5, "obj-42", "number", "int", 96, 5, "obj-39", "number", "int", 67, 5, "obj-36", "number", "int", 12, 5, "obj-30", "number", "int", 92, 5, "obj-26", "number", "int", 37, 5, "obj-25", "number", "int", 59, 5, "obj-22", "number", "int", 152, 5, "obj-19", "number", "int", 235, 5, "obj-18", "number", "int", 20, 5, "obj-13", "number", "int", 492, 5, "obj-12", "number", "int", 63, 5, "obj-9", "number", "int", 36 ]
						}
, 						{
							"number" : 4,
							"data" : [ 5, "obj-47", "kslider", "int", 92, 5, "obj-46", "number", "int", 92, 5, "obj-45", "number", "int", 59, 5, "obj-44", "number", "int", 324, 5, "obj-42", "number", "int", 102, 5, "obj-39", "number", "int", 93, 5, "obj-36", "number", "int", 152, 5, "obj-30", "number", "int", 92, 5, "obj-26", "number", "int", 37, 5, "obj-25", "number", "int", 59, 5, "obj-22", "number", "int", 59, 5, "obj-19", "number", "int", 235, 5, "obj-18", "number", "int", 20, 5, "obj-13", "number", "int", 492, 5, "obj-12", "number", "int", 63, 5, "obj-9", "number", "int", 456 ]
						}
, 						{
							"number" : 5,
							"data" : [ 5, "obj-47", "kslider", "int", 157, 5, "obj-46", "number", "int", 157, 5, "obj-45", "number", "int", 232, 5, "obj-44", "number", "int", 402, 5, "obj-42", "number", "int", 142, 5, "obj-39", "number", "int", 142, 5, "obj-36", "number", "int", 152, 5, "obj-30", "number", "int", 157, 5, "obj-26", "number", "int", 37, 5, "obj-25", "number", "int", 132, 5, "obj-22", "number", "int", 232, 5, "obj-19", "number", "int", 235, 5, "obj-18", "number", "int", 20, 5, "obj-13", "number", "int", 492, 5, "obj-12", "number", "int", 63, 5, "obj-9", "number", "int", 456 ]
						}
, 						{
							"number" : 6,
							"data" : [ 5, "obj-47", "kslider", "int", 166, 5, "obj-46", "number", "int", 166, 5, "obj-45", "number", "int", 185, 5, "obj-44", "number", "int", 199, 5, "obj-42", "number", "int", 149, 5, "obj-39", "number", "int", 150, 5, "obj-36", "number", "int", 73, 5, "obj-30", "number", "int", 166, 5, "obj-26", "number", "int", 37, 5, "obj-25", "number", "int", 132, 5, "obj-22", "number", "int", 185, 5, "obj-19", "number", "int", 235, 5, "obj-18", "number", "int", 20, 5, "obj-13", "number", "int", 492, 5, "obj-12", "number", "int", 63, 5, "obj-9", "number", "int", 220 ]
						}
, 						{
							"number" : 7,
							"data" : [ 5, "obj-47", "kslider", "int", 56, 5, "obj-46", "number", "int", 56, 5, "obj-45", "number", "int", 122, 5, "obj-44", "number", "int", 350, 5, "obj-42", "number", "int", 58, 5, "obj-39", "number", "int", 77, 5, "obj-36", "number", "int", 73, 5, "obj-30", "number", "int", 56, 5, "obj-26", "number", "int", 37, 5, "obj-25", "number", "int", 52, 5, "obj-22", "number", "int", 122, 5, "obj-19", "number", "int", 235, 5, "obj-18", "number", "int", 20, 5, "obj-13", "number", "int", 492, 5, "obj-12", "number", "int", 63, 5, "obj-9", "number", "int", 220 ]
						}
, 						{
							"number" : 8,
							"data" : [ 5, "obj-47", "kslider", "int", 68, 5, "obj-46", "number", "int", 68, 5, "obj-45", "number", "int", 162, 5, "obj-44", "number", "int", 115, 5, "obj-42", "number", "int", 74, 5, "obj-39", "number", "int", 69, 5, "obj-36", "number", "int", 39, 5, "obj-30", "number", "int", 68, 5, "obj-26", "number", "int", 37, 5, "obj-25", "number", "int", 52, 5, "obj-22", "number", "int", 162, 5, "obj-19", "number", "int", 235, 5, "obj-18", "number", "int", 20, 5, "obj-13", "number", "int", 492, 5, "obj-12", "number", "int", 63, 5, "obj-9", "number", "int", 118 ]
						}
, 						{
							"number" : 9,
							"data" : [ 5, "obj-47", "kslider", "int", 110, 5, "obj-46", "number", "int", 110, 5, "obj-45", "number", "int", 112, 5, "obj-44", "number", "int", 282, 5, "obj-42", "number", "int", 122, 5, "obj-39", "number", "int", 124, 5, "obj-36", "number", "int", 39, 5, "obj-30", "number", "int", 110, 5, "obj-26", "number", "int", 37, 5, "obj-25", "number", "int", 93, 5, "obj-22", "number", "int", 112, 5, "obj-19", "number", "int", 235, 5, "obj-18", "number", "int", 20, 5, "obj-13", "number", "int", 492, 5, "obj-12", "number", "int", 63, 5, "obj-9", "number", "int", 118 ]
						}
, 						{
							"number" : 10,
							"data" : [ 5, "obj-47", "kslider", "int", -219, 5, "obj-46", "number", "int", -219, 5, "obj-45", "number", "int", 174, 5, "obj-44", "number", "int", 279, 5, "obj-42", "number", "int", -219, 5, "obj-39", "number", "int", -211, 5, "obj-36", "number", "int", 39, 5, "obj-30", "number", "int", -219, 5, "obj-26", "number", "int", 37, 5, "obj-25", "number", "int", -225, 5, "obj-22", "number", "int", 174, 5, "obj-19", "number", "int", 235, 5, "obj-18", "number", "int", 20, 5, "obj-13", "number", "int", 492, 5, "obj-12", "number", "int", 63, 5, "obj-9", "number", "int", 118 ]
						}
, 						{
							"number" : 11,
							"data" : [ 5, "obj-47", "kslider", "int", 36, 5, "obj-46", "number", "int", 36, 5, "obj-45", "number", "int", 100, 5, "obj-44", "number", "int", 192, 5, "obj-42", "number", "int", 37, 5, "obj-39", "number", "int", 25, 5, "obj-36", "number", "int", 154, 5, "obj-30", "number", "int", 36, 5, "obj-26", "number", "int", 37, 5, "obj-25", "number", "int", 1, 5, "obj-22", "number", "int", 100, 5, "obj-19", "number", "int", 235, 5, "obj-18", "number", "int", 20, 5, "obj-13", "number", "int", 492, 5, "obj-12", "number", "int", 63, 5, "obj-9", "number", "int", 463 ]
						}
, 						{
							"number" : 12,
							"data" : [ 5, "obj-47", "kslider", "int", 86, 5, "obj-46", "number", "int", 86, 5, "obj-45", "number", "int", 141, 5, "obj-44", "number", "int", 189, 5, "obj-42", "number", "int", 93, 5, "obj-39", "number", "int", 104, 5, "obj-36", "number", "int", 39, 5, "obj-30", "number", "int", 86, 5, "obj-26", "number", "int", 37, 5, "obj-25", "number", "int", 67, 5, "obj-22", "number", "int", 141, 5, "obj-19", "number", "int", 235, 5, "obj-18", "number", "int", 20, 5, "obj-13", "number", "int", 492, 5, "obj-12", "number", "int", 63, 5, "obj-9", "number", "int", 118 ]
						}
, 						{
							"number" : 13,
							"data" : [ 5, "obj-47", "kslider", "int", 115, 5, "obj-46", "number", "int", 115, 5, "obj-45", "number", "int", 131, 5, "obj-44", "number", "int", 366, 5, "obj-42", "number", "int", 125, 5, "obj-39", "number", "int", 54, 5, "obj-36", "number", "int", 39, 5, "obj-30", "number", "int", 115, 5, "obj-26", "number", "int", 158, 5, "obj-25", "number", "int", 38, 5, "obj-22", "number", "int", 131, 5, "obj-19", "number", "int", 235, 5, "obj-18", "number", "int", 20, 5, "obj-13", "number", "int", 492, 5, "obj-12", "number", "int", 63, 5, "obj-9", "number", "int", 118 ]
						}
, 						{
							"number" : 14,
							"data" : [ 5, "obj-47", "kslider", "int", 168, 5, "obj-46", "number", "int", 168, 5, "obj-45", "number", "int", 173, 5, "obj-44", "number", "int", 543, 5, "obj-42", "number", "int", 176, 5, "obj-39", "number", "int", 168, 5, "obj-36", "number", "int", 39, 5, "obj-30", "number", "int", 168, 5, "obj-26", "number", "int", 218, 5, "obj-25", "number", "int", -29, 5, "obj-22", "number", "int", 173, 5, "obj-19", "number", "int", 235, 5, "obj-18", "number", "int", 20, 5, "obj-13", "number", "int", 492, 5, "obj-12", "number", "int", 63, 5, "obj-9", "number", "int", 118 ]
						}
, 						{
							"number" : 15,
							"data" : [ 5, "obj-47", "kslider", "int", -200, 5, "obj-46", "number", "int", -200, 5, "obj-45", "number", "int", 73, 5, "obj-44", "number", "int", 372, 5, "obj-42", "number", "int", -194, 5, "obj-39", "number", "int", -198, 5, "obj-36", "number", "int", 154, 5, "obj-30", "number", "int", -200, 5, "obj-26", "number", "int", 37, 5, "obj-25", "number", "int", -225, 5, "obj-22", "number", "int", 73, 5, "obj-19", "number", "int", 235, 5, "obj-18", "number", "int", 20, 5, "obj-13", "number", "int", 492, 5, "obj-12", "number", "int", 63, 5, "obj-9", "number", "int", 463 ]
						}
, 						{
							"number" : 16,
							"data" : [ 5, "obj-47", "kslider", "int", 32, 5, "obj-46", "number", "int", 32, 5, "obj-45", "number", "int", 139, 5, "obj-44", "number", "int", 311, 5, "obj-42", "number", "int", 33, 5, "obj-39", "number", "int", 40, 5, "obj-36", "number", "int", 110, 5, "obj-30", "number", "int", 32, 5, "obj-26", "number", "int", 37, 5, "obj-25", "number", "int", 1, 5, "obj-22", "number", "int", 139, 5, "obj-19", "number", "int", 235, 5, "obj-18", "number", "int", 20, 5, "obj-13", "number", "int", 492, 5, "obj-12", "number", "int", 63, 5, "obj-9", "number", "int", 330 ]
						}
, 						{
							"number" : 17,
							"data" : [ 5, "obj-47", "kslider", "int", 10, 5, "obj-46", "number", "int", 10, 5, "obj-45", "number", "int", 34, 5, "obj-44", "number", "int", 367, 5, "obj-42", "number", "int", 16, 5, "obj-39", "number", "int", 111, 5, "obj-36", "number", "int", 39, 5, "obj-30", "number", "int", 10, 5, "obj-26", "number", "int", 158, 5, "obj-25", "number", "int", -20, 5, "obj-22", "number", "int", 34, 5, "obj-19", "number", "int", 235, 5, "obj-18", "number", "int", 20, 5, "obj-13", "number", "int", 492, 5, "obj-12", "number", "int", 63, 5, "obj-9", "number", "int", 118 ]
						}
, 						{
							"number" : 18,
							"data" : [ 5, "obj-47", "kslider", "int", -20, 5, "obj-46", "number", "int", -20, 5, "obj-45", "number", "int", 192, 5, "obj-44", "number", "int", 364, 5, "obj-42", "number", "int", -18, 5, "obj-39", "number", "int", -11, 5, "obj-36", "number", "int", 39, 5, "obj-30", "number", "int", -20, 5, "obj-26", "number", "int", -31, 5, "obj-25", "number", "int", -20, 5, "obj-22", "number", "int", 192, 5, "obj-19", "number", "int", 235, 5, "obj-18", "number", "int", 20, 5, "obj-13", "number", "int", 492, 5, "obj-12", "number", "int", 63, 5, "obj-9", "number", "int", 118 ]
						}
, 						{
							"number" : 19,
							"data" : [ 5, "obj-47", "kslider", "int", 397, 5, "obj-46", "number", "int", 397, 5, "obj-45", "number", "int", 168, 5, "obj-44", "number", "int", 431, 5, "obj-42", "number", "int", 407, 5, "obj-39", "number", "int", 398, 5, "obj-36", "number", "int", 39, 5, "obj-30", "number", "int", 397, 5, "obj-26", "number", "int", -31, 5, "obj-25", "number", "int", 397, 5, "obj-22", "number", "int", 168, 5, "obj-19", "number", "int", 235, 5, "obj-18", "number", "int", 20, 5, "obj-13", "number", "int", 492, 5, "obj-12", "number", "int", 63, 5, "obj-9", "number", "int", 118 ]
						}
, 						{
							"number" : 20,
							"data" : [ 5, "obj-47", "kslider", "int", 49, 5, "obj-46", "number", "int", 49, 5, "obj-45", "number", "int", 91, 5, "obj-44", "number", "int", 192, 5, "obj-42", "number", "int", 55, 5, "obj-39", "number", "int", 54, 5, "obj-36", "number", "int", 39, 5, "obj-30", "number", "int", 49, 5, "obj-26", "number", "int", 7, 5, "obj-25", "number", "int", 43, 5, "obj-22", "number", "int", 91, 5, "obj-19", "number", "int", 235, 5, "obj-18", "number", "int", 20, 5, "obj-13", "number", "int", 492, 5, "obj-12", "number", "int", 63, 5, "obj-9", "number", "int", 118 ]
						}
, 						{
							"number" : 21,
							"data" : [ 5, "obj-47", "kslider", "int", 59, 5, "obj-46", "number", "int", 59, 5, "obj-45", "number", "int", 102, 5, "obj-44", "number", "int", 229, 5, "obj-42", "number", "int", 70, 5, "obj-39", "number", "int", 93, 5, "obj-36", "number", "int", 73, 5, "obj-30", "number", "int", 59, 5, "obj-26", "number", "int", 37, 5, "obj-25", "number", "int", 52, 5, "obj-22", "number", "int", 102, 5, "obj-19", "number", "int", 235, 5, "obj-18", "number", "int", 20, 5, "obj-13", "number", "int", 492, 5, "obj-12", "number", "int", 63, 5, "obj-9", "number", "int", 220 ]
						}
, 						{
							"number" : 22,
							"data" : [ 5, "obj-47", "kslider", "int", 94, 5, "obj-46", "number", "int", 94, 5, "obj-45", "number", "int", 202, 5, "obj-44", "number", "int", 424, 5, "obj-42", "number", "int", 100, 5, "obj-39", "number", "int", 97, 5, "obj-36", "number", "int", 39, 5, "obj-30", "number", "int", 94, 5, "obj-26", "number", "int", 7, 5, "obj-25", "number", "int", 89, 5, "obj-22", "number", "int", 202, 5, "obj-19", "number", "int", 235, 5, "obj-18", "number", "int", 20, 5, "obj-13", "number", "int", 492, 5, "obj-12", "number", "int", 63, 5, "obj-9", "number", "int", 118 ]
						}
, 						{
							"number" : 23,
							"data" : [ 5, "obj-47", "kslider", "int", 64, 5, "obj-46", "number", "int", 64, 5, "obj-45", "number", "int", 206, 5, "obj-44", "number", "int", 64, 5, "obj-42", "number", "int", 66, 5, "obj-39", "number", "int", 74, 5, "obj-36", "number", "int", 39, 5, "obj-30", "number", "int", 64, 5, "obj-26", "number", "int", 7, 5, "obj-25", "number", "int", 61, 5, "obj-22", "number", "int", 206, 5, "obj-19", "number", "int", 235, 5, "obj-18", "number", "int", 20, 5, "obj-13", "number", "int", 492, 5, "obj-12", "number", "int", 63, 5, "obj-9", "number", "int", 118 ]
						}
, 						{
							"number" : 24,
							"data" : [ 5, "obj-47", "kslider", "int", 66, 5, "obj-46", "number", "int", 66, 5, "obj-45", "number", "int", 163, 5, "obj-44", "number", "int", 70, 5, "obj-42", "number", "int", 75, 5, "obj-39", "number", "int", 77, 5, "obj-36", "number", "int", 39, 5, "obj-30", "number", "int", 66, 5, "obj-26", "number", "int", 71, 5, "obj-25", "number", "int", 61, 5, "obj-22", "number", "int", 163, 5, "obj-19", "number", "int", 235, 5, "obj-18", "number", "int", 20, 5, "obj-13", "number", "int", 492, 5, "obj-12", "number", "int", 63, 5, "obj-9", "number", "int", 118 ]
						}
, 						{
							"number" : 25,
							"data" : [ 5, "obj-47", "kslider", "int", 187, 5, "obj-46", "number", "int", 187, 5, "obj-45", "number", "int", 129, 5, "obj-44", "number", "int", 142, 5, "obj-42", "number", "int", 195, 5, "obj-39", "number", "int", 188, 5, "obj-36", "number", "int", 39, 5, "obj-30", "number", "int", 187, 5, "obj-26", "number", "int", 218, 5, "obj-25", "number", "int", 61, 5, "obj-22", "number", "int", 129, 5, "obj-19", "number", "int", 235, 5, "obj-18", "number", "int", 20, 5, "obj-13", "number", "int", 492, 5, "obj-12", "number", "int", 63, 5, "obj-9", "number", "int", 118 ]
						}
, 						{
							"number" : 26,
							"data" : [ 5, "obj-47", "kslider", "int", 149, 5, "obj-46", "number", "int", 149, 5, "obj-45", "number", "int", 210, 5, "obj-44", "number", "int", 198, 5, "obj-42", "number", "int", 159, 5, "obj-39", "number", "int", 107, 5, "obj-36", "number", "int", 39, 5, "obj-30", "number", "int", 149, 5, "obj-26", "number", "int", 78, 5, "obj-25", "number", "int", 77, 5, "obj-22", "number", "int", 210, 5, "obj-19", "number", "int", 235, 5, "obj-18", "number", "int", 20, 5, "obj-13", "number", "int", 492, 5, "obj-12", "number", "int", 63, 5, "obj-9", "number", "int", 118 ]
						}
, 						{
							"number" : 27,
							"data" : [ 5, "obj-47", "kslider", "int", 78, 5, "obj-46", "number", "int", 78, 5, "obj-45", "number", "int", 84, 5, "obj-44", "number", "int", 291, 5, "obj-42", "number", "int", 86, 5, "obj-39", "number", "int", 95, 5, "obj-36", "number", "int", 39, 5, "obj-30", "number", "int", 78, 5, "obj-26", "number", "int", 33, 5, "obj-25", "number", "int", 77, 5, "obj-22", "number", "int", 84, 5, "obj-19", "number", "int", 235, 5, "obj-18", "number", "int", 20, 5, "obj-13", "number", "int", 492, 5, "obj-12", "number", "int", 63, 5, "obj-9", "number", "int", 118 ]
						}
, 						{
							"number" : 28,
							"data" : [ 5, "obj-47", "kslider", "int", 99, 5, "obj-46", "number", "int", 99, 5, "obj-45", "number", "int", 115, 5, "obj-44", "number", "int", 110, 5, "obj-42", "number", "int", 109, 5, "obj-39", "number", "int", 105, 5, "obj-36", "number", "int", 39, 5, "obj-30", "number", "int", 99, 5, "obj-26", "number", "int", 33, 5, "obj-25", "number", "int", 86, 5, "obj-22", "number", "int", 115, 5, "obj-19", "number", "int", 235, 5, "obj-18", "number", "int", 20, 5, "obj-13", "number", "int", 492, 5, "obj-12", "number", "int", 63, 5, "obj-9", "number", "int", 118 ]
						}
 ]
				}

			}
, 			{
				"box" : 				{
					"maxclass" : "newobj",
					"text" : "random 12",
					"fontsize" : 9.0,
					"numinlets" : 2,
					"numoutlets" : 1,
					"fontname" : "Arial",
					"id" : "obj-4",
					"patching_rect" : [ 364.0, 359.0, 58.0, 17.0 ],
					"outlettype" : [ "int" ]
				}

			}
, 			{
				"box" : 				{
					"maxclass" : "newobj",
					"text" : "random 12",
					"fontsize" : 9.0,
					"numinlets" : 2,
					"numoutlets" : 1,
					"fontname" : "Arial",
					"id" : "obj-5",
					"patching_rect" : [ 121.0, 356.0, 58.0, 17.0 ],
					"outlettype" : [ "int" ]
				}

			}
, 			{
				"box" : 				{
					"maxclass" : "newobj",
					"text" : "receive delay",
					"fontsize" : 9.0,
					"numinlets" : 0,
					"numoutlets" : 1,
					"fontname" : "Arial",
					"id" : "obj-6",
					"patching_rect" : [ 230.0, 303.0, 70.0, 17.0 ],
					"outlettype" : [ "" ]
				}

			}
, 			{
				"box" : 				{
					"maxclass" : "newobj",
					"text" : "send delay",
					"fontsize" : 9.0,
					"numinlets" : 1,
					"numoutlets" : 0,
					"fontname" : "Arial",
					"id" : "obj-7",
					"patching_rect" : [ 384.0, 91.0, 55.0, 17.0 ]
				}

			}
, 			{
				"box" : 				{
					"maxclass" : "newobj",
					"text" : "/ 3",
					"fontsize" : 9.0,
					"numinlets" : 2,
					"numoutlets" : 1,
					"fontname" : "Arial",
					"id" : "obj-8",
					"patching_rect" : [ 384.0, 68.0, 27.0, 17.0 ],
					"outlettype" : [ "int" ]
				}

			}
, 			{
				"box" : 				{
					"maxclass" : "number",
					"fontsize" : 9.0,
					"bgcolor" : [ 0.866667, 0.866667, 0.866667, 1.0 ],
					"numinlets" : 1,
					"triscale" : 0.9,
					"minimum" : 10,
					"htextcolor" : [ 0.870588, 0.870588, 0.870588, 1.0 ],
					"numoutlets" : 2,
					"fontname" : "Arial",
					"id" : "obj-9",
					"patching_rect" : [ 311.0, 37.0, 44.0, 17.0 ],
					"outlettype" : [ "int", "bang" ]
				}

			}
, 			{
				"box" : 				{
					"maxclass" : "toggle",
					"numinlets" : 1,
					"numoutlets" : 1,
					"id" : "obj-10",
					"patching_rect" : [ 256.0, 35.0, 15.0, 15.0 ],
					"outlettype" : [ "int" ]
				}

			}
, 			{
				"box" : 				{
					"maxclass" : "newobj",
					"text" : "metro 1500",
					"fontsize" : 9.0,
					"numinlets" : 2,
					"numoutlets" : 1,
					"fontname" : "Arial",
					"id" : "obj-11",
					"patching_rect" : [ 258.0, 59.0, 64.0, 17.0 ],
					"outlettype" : [ "bang" ]
				}

			}
, 			{
				"box" : 				{
					"maxclass" : "number",
					"fontsize" : 9.0,
					"bgcolor" : [ 0.866667, 0.866667, 0.866667, 1.0 ],
					"numinlets" : 1,
					"triscale" : 0.9,
					"htextcolor" : [ 0.870588, 0.870588, 0.870588, 1.0 ],
					"numoutlets" : 2,
					"fontname" : "Arial",
					"id" : "obj-12",
					"patching_rect" : [ 536.0, 144.0, 35.0, 17.0 ],
					"outlettype" : [ "int", "bang" ]
				}

			}
, 			{
				"box" : 				{
					"maxclass" : "number",
					"fontsize" : 9.0,
					"bgcolor" : [ 0.866667, 0.866667, 0.866667, 1.0 ],
					"numinlets" : 1,
					"triscale" : 0.9,
					"htextcolor" : [ 0.870588, 0.870588, 0.870588, 1.0 ],
					"numoutlets" : 2,
					"fontname" : "Arial",
					"id" : "obj-13",
					"patching_rect" : [ 525.0, 124.0, 35.0, 17.0 ],
					"outlettype" : [ "int", "bang" ]
				}

			}
, 			{
				"box" : 				{
					"maxclass" : "newobj",
					"text" : "+ 50",
					"fontsize" : 9.0,
					"numinlets" : 2,
					"numoutlets" : 1,
					"fontname" : "Arial",
					"id" : "obj-14",
					"patching_rect" : [ 465.0, 168.0, 81.0, 17.0 ],
					"outlettype" : [ "int" ]
				}

			}
, 			{
				"box" : 				{
					"maxclass" : "newobj",
					"text" : "random 2000",
					"fontsize" : 9.0,
					"numinlets" : 2,
					"numoutlets" : 1,
					"fontname" : "Arial",
					"id" : "obj-15",
					"patching_rect" : [ 465.0, 144.0, 70.0, 17.0 ],
					"outlettype" : [ "int" ]
				}

			}
, 			{
				"box" : 				{
					"maxclass" : "comment",
					"text" : "estensione",
					"fontsize" : 9.0,
					"numinlets" : 1,
					"numoutlets" : 0,
					"fontname" : "Arial",
					"id" : "obj-16",
					"patching_rect" : [ 561.0, 124.0, 61.0, 17.0 ]
				}

			}
, 			{
				"box" : 				{
					"maxclass" : "comment",
					"text" : "base",
					"fontsize" : 9.0,
					"numinlets" : 1,
					"numoutlets" : 0,
					"fontname" : "Arial",
					"id" : "obj-17",
					"patching_rect" : [ 575.0, 144.0, 34.0, 17.0 ]
				}

			}
, 			{
				"box" : 				{
					"maxclass" : "number",
					"fontsize" : 9.0,
					"bgcolor" : [ 0.866667, 0.866667, 0.866667, 1.0 ],
					"numinlets" : 1,
					"triscale" : 0.9,
					"htextcolor" : [ 0.870588, 0.870588, 0.870588, 1.0 ],
					"numoutlets" : 2,
					"fontname" : "Arial",
					"id" : "obj-18",
					"patching_rect" : [ 320.0, 144.0, 35.0, 17.0 ],
					"outlettype" : [ "int", "bang" ]
				}

			}
, 			{
				"box" : 				{
					"maxclass" : "number",
					"fontsize" : 9.0,
					"bgcolor" : [ 0.866667, 0.866667, 0.866667, 1.0 ],
					"numinlets" : 1,
					"triscale" : 0.9,
					"htextcolor" : [ 0.870588, 0.870588, 0.870588, 1.0 ],
					"numoutlets" : 2,
					"fontname" : "Arial",
					"id" : "obj-19",
					"patching_rect" : [ 303.0, 124.0, 35.0, 17.0 ],
					"outlettype" : [ "int", "bang" ]
				}

			}
, 			{
				"box" : 				{
					"maxclass" : "newobj",
					"text" : "+ 40",
					"fontsize" : 9.0,
					"numinlets" : 2,
					"numoutlets" : 1,
					"fontname" : "Arial",
					"id" : "obj-20",
					"patching_rect" : [ 258.0, 168.0, 72.0, 17.0 ],
					"outlettype" : [ "int" ]
				}

			}
, 			{
				"box" : 				{
					"maxclass" : "newobj",
					"text" : "random 61",
					"fontsize" : 9.0,
					"numinlets" : 2,
					"numoutlets" : 1,
					"fontname" : "Arial",
					"id" : "obj-21",
					"patching_rect" : [ 258.0, 144.0, 55.0, 17.0 ],
					"outlettype" : [ "int" ]
				}

			}
, 			{
				"box" : 				{
					"maxclass" : "number",
					"fontsize" : 9.0,
					"bgcolor" : [ 0.866667, 0.866667, 0.866667, 1.0 ],
					"numinlets" : 1,
					"triscale" : 0.9,
					"htextcolor" : [ 0.870588, 0.870588, 0.870588, 1.0 ],
					"numoutlets" : 2,
					"fontname" : "Arial",
					"id" : "obj-22",
					"patching_rect" : [ 258.0, 191.0, 35.0, 17.0 ],
					"outlettype" : [ "int", "bang" ]
				}

			}
, 			{
				"box" : 				{
					"maxclass" : "comment",
					"text" : "estensione",
					"fontsize" : 9.0,
					"numinlets" : 1,
					"numoutlets" : 0,
					"fontname" : "Arial",
					"id" : "obj-23",
					"patching_rect" : [ 342.0, 124.0, 61.0, 17.0 ]
				}

			}
, 			{
				"box" : 				{
					"maxclass" : "comment",
					"text" : "base",
					"fontsize" : 9.0,
					"numinlets" : 1,
					"numoutlets" : 0,
					"fontname" : "Arial",
					"id" : "obj-24",
					"patching_rect" : [ 359.0, 144.0, 34.0, 17.0 ]
				}

			}
, 			{
				"box" : 				{
					"maxclass" : "number",
					"fontsize" : 9.0,
					"bgcolor" : [ 0.866667, 0.866667, 0.866667, 1.0 ],
					"numinlets" : 1,
					"triscale" : 0.9,
					"htextcolor" : [ 0.870588, 0.870588, 0.870588, 1.0 ],
					"numoutlets" : 2,
					"fontname" : "Arial",
					"id" : "obj-25",
					"patching_rect" : [ 160.0, 144.0, 35.0, 17.0 ],
					"outlettype" : [ "int", "bang" ]
				}

			}
, 			{
				"box" : 				{
					"maxclass" : "number",
					"fontsize" : 9.0,
					"bgcolor" : [ 0.866667, 0.866667, 0.866667, 1.0 ],
					"numinlets" : 1,
					"triscale" : 0.9,
					"htextcolor" : [ 0.870588, 0.870588, 0.870588, 1.0 ],
					"numoutlets" : 2,
					"fontname" : "Arial",
					"id" : "obj-26",
					"patching_rect" : [ 143.0, 124.0, 35.0, 17.0 ],
					"outlettype" : [ "int", "bang" ]
				}

			}
, 			{
				"box" : 				{
					"maxclass" : "newobj",
					"text" : "+ 48",
					"fontsize" : 9.0,
					"numinlets" : 2,
					"numoutlets" : 1,
					"fontname" : "Arial",
					"id" : "obj-27",
					"patching_rect" : [ 98.0, 168.0, 72.0, 17.0 ],
					"outlettype" : [ "int" ]
				}

			}
, 			{
				"box" : 				{
					"maxclass" : "newobj",
					"text" : "random 25",
					"fontsize" : 9.0,
					"numinlets" : 2,
					"numoutlets" : 1,
					"fontname" : "Arial",
					"id" : "obj-28",
					"patching_rect" : [ 98.0, 144.0, 55.0, 17.0 ],
					"outlettype" : [ "int" ]
				}

			}
, 			{
				"box" : 				{
					"maxclass" : "button",
					"numinlets" : 1,
					"numoutlets" : 1,
					"id" : "obj-29",
					"patching_rect" : [ 258.0, 85.0, 15.0, 15.0 ],
					"outlettype" : [ "bang" ]
				}

			}
, 			{
				"box" : 				{
					"maxclass" : "number",
					"fontsize" : 9.0,
					"bgcolor" : [ 0.866667, 0.866667, 0.866667, 1.0 ],
					"format" : 4,
					"numinlets" : 1,
					"triscale" : 0.9,
					"htextcolor" : [ 0.870588, 0.870588, 0.870588, 1.0 ],
					"numoutlets" : 2,
					"fontname" : "Arial",
					"id" : "obj-30",
					"patching_rect" : [ 98.0, 191.0, 35.0, 17.0 ],
					"outlettype" : [ "int", "bang" ]
				}

			}
, 			{
				"box" : 				{
					"maxclass" : "comment",
					"text" : "estensione",
					"fontsize" : 9.0,
					"numinlets" : 1,
					"numoutlets" : 0,
					"fontname" : "Arial",
					"id" : "obj-31",
					"patching_rect" : [ 182.0, 124.0, 61.0, 17.0 ]
				}

			}
, 			{
				"box" : 				{
					"maxclass" : "comment",
					"text" : "base",
					"fontsize" : 9.0,
					"numinlets" : 1,
					"numoutlets" : 0,
					"fontname" : "Arial",
					"id" : "obj-32",
					"patching_rect" : [ 199.0, 144.0, 34.0, 17.0 ]
				}

			}
, 			{
				"box" : 				{
					"maxclass" : "newobj",
					"text" : "noteout 1",
					"fontsize" : 9.0,
					"numinlets" : 3,
					"numoutlets" : 0,
					"fontname" : "Arial",
					"id" : "obj-33",
					"patching_rect" : [ 179.0, 548.0, 48.0, 17.0 ]
				}

			}
, 			{
				"box" : 				{
					"maxclass" : "newobj",
					"text" : "makenote 60 300",
					"fontsize" : 9.0,
					"numinlets" : 3,
					"numoutlets" : 2,
					"fontname" : "Arial",
					"id" : "obj-34",
					"patching_rect" : [ 177.0, 503.0, 85.0, 17.0 ],
					"outlettype" : [ "int", "int" ]
				}

			}
, 			{
				"box" : 				{
					"maxclass" : "newobj",
					"text" : "* 2",
					"fontsize" : 9.0,
					"numinlets" : 2,
					"numoutlets" : 1,
					"fontname" : "Arial",
					"id" : "obj-35",
					"patching_rect" : [ 308.0, 360.0, 27.0, 17.0 ],
					"outlettype" : [ "int" ]
				}

			}
, 			{
				"box" : 				{
					"maxclass" : "number",
					"fontsize" : 9.0,
					"bgcolor" : [ 0.866667, 0.866667, 0.866667, 1.0 ],
					"numinlets" : 1,
					"triscale" : 0.9,
					"htextcolor" : [ 0.870588, 0.870588, 0.870588, 1.0 ],
					"numoutlets" : 2,
					"fontname" : "Arial",
					"id" : "obj-36",
					"patching_rect" : [ 230.0, 326.0, 35.0, 17.0 ],
					"outlettype" : [ "int", "bang" ]
				}

			}
, 			{
				"box" : 				{
					"maxclass" : "newobj",
					"text" : "pipe 0 200",
					"fontsize" : 9.0,
					"numinlets" : 2,
					"numoutlets" : 1,
					"fontname" : "Arial",
					"id" : "obj-37",
					"patching_rect" : [ 177.0, 387.0, 58.0, 17.0 ],
					"outlettype" : [ "" ]
				}

			}
, 			{
				"box" : 				{
					"maxclass" : "newobj",
					"text" : "+ 7",
					"fontsize" : 9.0,
					"numinlets" : 2,
					"numoutlets" : 1,
					"fontname" : "Arial",
					"id" : "obj-38",
					"patching_rect" : [ 255.0, 410.0, 27.0, 17.0 ],
					"outlettype" : [ "int" ]
				}

			}
, 			{
				"box" : 				{
					"maxclass" : "number",
					"fontsize" : 9.0,
					"bgcolor" : [ 0.866667, 0.866667, 0.866667, 1.0 ],
					"format" : 4,
					"numinlets" : 1,
					"triscale" : 0.9,
					"htextcolor" : [ 0.870588, 0.870588, 0.870588, 1.0 ],
					"numoutlets" : 2,
					"fontname" : "Arial",
					"id" : "obj-39",
					"patching_rect" : [ 255.0, 435.0, 35.0, 17.0 ],
					"outlettype" : [ "int", "bang" ]
				}

			}
, 			{
				"box" : 				{
					"maxclass" : "comment",
					"text" : "NOTA 3",
					"fontsize" : 9.0,
					"numinlets" : 1,
					"numoutlets" : 0,
					"fontname" : "Arial",
					"id" : "obj-40",
					"patching_rect" : [ 292.0, 435.0, 41.0, 17.0 ]
				}

			}
, 			{
				"box" : 				{
					"maxclass" : "newobj",
					"text" : "+ 4",
					"fontsize" : 9.0,
					"numinlets" : 2,
					"numoutlets" : 1,
					"fontname" : "Arial",
					"id" : "obj-41",
					"patching_rect" : [ 177.0, 410.0, 27.0, 17.0 ],
					"outlettype" : [ "int" ]
				}

			}
, 			{
				"box" : 				{
					"maxclass" : "number",
					"fontsize" : 9.0,
					"bgcolor" : [ 0.866667, 0.866667, 0.866667, 1.0 ],
					"format" : 4,
					"numinlets" : 1,
					"triscale" : 0.9,
					"htextcolor" : [ 0.870588, 0.870588, 0.870588, 1.0 ],
					"numoutlets" : 2,
					"fontname" : "Arial",
					"id" : "obj-42",
					"patching_rect" : [ 177.0, 435.0, 35.0, 17.0 ],
					"outlettype" : [ "int", "bang" ]
				}

			}
, 			{
				"box" : 				{
					"maxclass" : "comment",
					"text" : "NOTA 2",
					"fontsize" : 9.0,
					"numinlets" : 1,
					"numoutlets" : 0,
					"fontname" : "Arial",
					"id" : "obj-43",
					"patching_rect" : [ 214.0, 435.0, 41.0, 17.0 ]
				}

			}
, 			{
				"box" : 				{
					"maxclass" : "number",
					"fontsize" : 9.0,
					"bgcolor" : [ 0.866667, 0.866667, 0.866667, 1.0 ],
					"numinlets" : 1,
					"triscale" : 0.9,
					"htextcolor" : [ 0.870588, 0.870588, 0.870588, 1.0 ],
					"numoutlets" : 2,
					"fontname" : "Arial",
					"id" : "obj-44",
					"patching_rect" : [ 465.0, 458.0, 35.0, 17.0 ],
					"outlettype" : [ "int", "bang" ]
				}

			}
, 			{
				"box" : 				{
					"maxclass" : "number",
					"fontsize" : 9.0,
					"bgcolor" : [ 0.866667, 0.866667, 0.866667, 1.0 ],
					"numinlets" : 1,
					"triscale" : 0.9,
					"htextcolor" : [ 0.870588, 0.870588, 0.870588, 1.0 ],
					"numoutlets" : 2,
					"fontname" : "Arial",
					"id" : "obj-45",
					"patching_rect" : [ 425.0, 393.0, 35.0, 17.0 ],
					"outlettype" : [ "int", "bang" ]
				}

			}
, 			{
				"box" : 				{
					"maxclass" : "number",
					"fontsize" : 9.0,
					"bgcolor" : [ 0.866667, 0.866667, 0.866667, 1.0 ],
					"format" : 4,
					"numinlets" : 1,
					"triscale" : 0.9,
					"htextcolor" : [ 0.870588, 0.870588, 0.870588, 1.0 ],
					"numoutlets" : 2,
					"fontname" : "Arial",
					"id" : "obj-46",
					"patching_rect" : [ 98.0, 435.0, 35.0, 17.0 ],
					"outlettype" : [ "int", "bang" ]
				}

			}
, 			{
				"box" : 				{
					"maxclass" : "kslider",
					"hkeycolor" : [ 0.501961, 0.501961, 0.501961, 1.0 ],
					"presentation_rect" : [ 0.0, 0.0, 336.0, 54.0 ],
					"numinlets" : 2,
					"numoutlets" : 2,
					"id" : "obj-47",
					"patching_rect" : [ 98.0, 233.0, 336.0, 54.0 ],
					"outlettype" : [ "int", "int" ]
				}

			}
, 			{
				"box" : 				{
					"maxclass" : "comment",
					"text" : "NOTA 1",
					"fontsize" : 9.0,
					"numinlets" : 1,
					"numoutlets" : 0,
					"fontname" : "Arial",
					"id" : "obj-48",
					"patching_rect" : [ 132.0, 435.0, 41.0, 17.0 ]
				}

			}
, 			{
				"box" : 				{
					"maxclass" : "comment",
					"text" : "VELOCITY",
					"fontsize" : 9.0,
					"numinlets" : 1,
					"numoutlets" : 0,
					"fontname" : "Arial",
					"id" : "obj-49",
					"patching_rect" : [ 371.0, 395.0, 53.0, 17.0 ]
				}

			}
, 			{
				"box" : 				{
					"maxclass" : "comment",
					"text" : "DURATA",
					"fontsize" : 9.0,
					"numinlets" : 1,
					"numoutlets" : 0,
					"fontname" : "Arial",
					"id" : "obj-50",
					"patching_rect" : [ 460.0, 443.0, 46.0, 17.0 ]
				}

			}
, 			{
				"box" : 				{
					"maxclass" : "comment",
					"text" : "Delay in millisecondi",
					"fontsize" : 9.0,
					"numinlets" : 1,
					"numoutlets" : 0,
					"fontname" : "Arial",
					"id" : "obj-51",
					"patching_rect" : [ 270.0, 327.0, 100.0, 17.0 ]
				}

			}
, 			{
				"box" : 				{
					"maxclass" : "newobj",
					"text" : "pipe 0 400",
					"fontsize" : 9.0,
					"numinlets" : 2,
					"numoutlets" : 1,
					"fontname" : "Arial",
					"id" : "obj-52",
					"patching_rect" : [ 255.0, 387.0, 58.0, 17.0 ],
					"outlettype" : [ "" ]
				}

			}
 ],
		"lines" : [ 			{
				"patchline" : 				{
					"source" : [ "obj-34", 0 ],
					"destination" : [ "obj-33", 0 ],
					"hidden" : 0,
					"midpoints" : [  ]
				}

			}
, 			{
				"patchline" : 				{
					"source" : [ "obj-34", 1 ],
					"destination" : [ "obj-33", 1 ],
					"hidden" : 0,
					"midpoints" : [  ]
				}

			}
, 			{
				"patchline" : 				{
					"source" : [ "obj-2", 0 ],
					"destination" : [ "obj-1", 0 ],
					"hidden" : 0,
					"midpoints" : [  ]
				}

			}
, 			{
				"patchline" : 				{
					"source" : [ "obj-1", 0 ],
					"destination" : [ "obj-3", 0 ],
					"hidden" : 0,
					"midpoints" : [  ]
				}

			}
, 			{
				"patchline" : 				{
					"source" : [ "obj-29", 0 ],
					"destination" : [ "obj-28", 0 ],
					"hidden" : 0,
					"midpoints" : [  ]
				}

			}
, 			{
				"patchline" : 				{
					"source" : [ "obj-28", 0 ],
					"destination" : [ "obj-27", 0 ],
					"hidden" : 0,
					"midpoints" : [  ]
				}

			}
, 			{
				"patchline" : 				{
					"source" : [ "obj-27", 0 ],
					"destination" : [ "obj-30", 0 ],
					"hidden" : 0,
					"midpoints" : [  ]
				}

			}
, 			{
				"patchline" : 				{
					"source" : [ "obj-30", 0 ],
					"destination" : [ "obj-47", 0 ],
					"hidden" : 0,
					"midpoints" : [  ]
				}

			}
, 			{
				"patchline" : 				{
					"source" : [ "obj-47", 0 ],
					"destination" : [ "obj-46", 0 ],
					"hidden" : 0,
					"midpoints" : [  ]
				}

			}
, 			{
				"patchline" : 				{
					"source" : [ "obj-29", 0 ],
					"destination" : [ "obj-5", 0 ],
					"hidden" : 0,
					"midpoints" : [  ]
				}

			}
, 			{
				"patchline" : 				{
					"source" : [ "obj-10", 0 ],
					"destination" : [ "obj-2", 0 ],
					"hidden" : 0,
					"midpoints" : [  ]
				}

			}
, 			{
				"patchline" : 				{
					"source" : [ "obj-26", 0 ],
					"destination" : [ "obj-28", 1 ],
					"hidden" : 0,
					"midpoints" : [  ]
				}

			}
, 			{
				"patchline" : 				{
					"source" : [ "obj-25", 0 ],
					"destination" : [ "obj-27", 1 ],
					"hidden" : 0,
					"midpoints" : [  ]
				}

			}
, 			{
				"patchline" : 				{
					"source" : [ "obj-47", 0 ],
					"destination" : [ "obj-37", 0 ],
					"hidden" : 0,
					"midpoints" : [  ]
				}

			}
, 			{
				"patchline" : 				{
					"source" : [ "obj-37", 0 ],
					"destination" : [ "obj-41", 0 ],
					"hidden" : 0,
					"midpoints" : [  ]
				}

			}
, 			{
				"patchline" : 				{
					"source" : [ "obj-41", 0 ],
					"destination" : [ "obj-42", 0 ],
					"hidden" : 0,
					"midpoints" : [  ]
				}

			}
, 			{
				"patchline" : 				{
					"source" : [ "obj-39", 0 ],
					"destination" : [ "obj-34", 0 ],
					"hidden" : 0,
					"midpoints" : [  ]
				}

			}
, 			{
				"patchline" : 				{
					"source" : [ "obj-42", 0 ],
					"destination" : [ "obj-34", 0 ],
					"hidden" : 0,
					"midpoints" : [  ]
				}

			}
, 			{
				"patchline" : 				{
					"source" : [ "obj-46", 0 ],
					"destination" : [ "obj-34", 0 ],
					"hidden" : 0,
					"midpoints" : [  ]
				}

			}
, 			{
				"patchline" : 				{
					"source" : [ "obj-5", 0 ],
					"destination" : [ "obj-41", 1 ],
					"hidden" : 0,
					"midpoints" : [  ]
				}

			}
, 			{
				"patchline" : 				{
					"source" : [ "obj-45", 0 ],
					"destination" : [ "obj-34", 1 ],
					"hidden" : 0,
					"midpoints" : [  ]
				}

			}
, 			{
				"patchline" : 				{
					"source" : [ "obj-36", 0 ],
					"destination" : [ "obj-37", 1 ],
					"hidden" : 0,
					"midpoints" : [  ]
				}

			}
, 			{
				"patchline" : 				{
					"source" : [ "obj-6", 0 ],
					"destination" : [ "obj-36", 0 ],
					"hidden" : 0,
					"midpoints" : [  ]
				}

			}
, 			{
				"patchline" : 				{
					"source" : [ "obj-44", 0 ],
					"destination" : [ "obj-34", 2 ],
					"hidden" : 0,
					"midpoints" : [  ]
				}

			}
, 			{
				"patchline" : 				{
					"source" : [ "obj-47", 0 ],
					"destination" : [ "obj-52", 0 ],
					"hidden" : 0,
					"midpoints" : [  ]
				}

			}
, 			{
				"patchline" : 				{
					"source" : [ "obj-52", 0 ],
					"destination" : [ "obj-38", 0 ],
					"hidden" : 0,
					"midpoints" : [  ]
				}

			}
, 			{
				"patchline" : 				{
					"source" : [ "obj-38", 0 ],
					"destination" : [ "obj-39", 0 ],
					"hidden" : 0,
					"midpoints" : [  ]
				}

			}
, 			{
				"patchline" : 				{
					"source" : [ "obj-3", 2 ],
					"destination" : [ "obj-10", 0 ],
					"hidden" : 0,
					"midpoints" : [  ]
				}

			}
, 			{
				"patchline" : 				{
					"source" : [ "obj-10", 0 ],
					"destination" : [ "obj-11", 0 ],
					"hidden" : 0,
					"midpoints" : [  ]
				}

			}
, 			{
				"patchline" : 				{
					"source" : [ "obj-11", 0 ],
					"destination" : [ "obj-29", 0 ],
					"hidden" : 0,
					"midpoints" : [  ]
				}

			}
, 			{
				"patchline" : 				{
					"source" : [ "obj-29", 0 ],
					"destination" : [ "obj-21", 0 ],
					"hidden" : 0,
					"midpoints" : [  ]
				}

			}
, 			{
				"patchline" : 				{
					"source" : [ "obj-21", 0 ],
					"destination" : [ "obj-20", 0 ],
					"hidden" : 0,
					"midpoints" : [  ]
				}

			}
, 			{
				"patchline" : 				{
					"source" : [ "obj-20", 0 ],
					"destination" : [ "obj-22", 0 ],
					"hidden" : 0,
					"midpoints" : [  ]
				}

			}
, 			{
				"patchline" : 				{
					"source" : [ "obj-4", 0 ],
					"destination" : [ "obj-38", 1 ],
					"hidden" : 0,
					"midpoints" : [  ]
				}

			}
, 			{
				"patchline" : 				{
					"source" : [ "obj-19", 0 ],
					"destination" : [ "obj-21", 1 ],
					"hidden" : 0,
					"midpoints" : [  ]
				}

			}
, 			{
				"patchline" : 				{
					"source" : [ "obj-35", 0 ],
					"destination" : [ "obj-52", 1 ],
					"hidden" : 0,
					"midpoints" : [  ]
				}

			}
, 			{
				"patchline" : 				{
					"source" : [ "obj-36", 0 ],
					"destination" : [ "obj-35", 0 ],
					"hidden" : 0,
					"midpoints" : [  ]
				}

			}
, 			{
				"patchline" : 				{
					"source" : [ "obj-9", 0 ],
					"destination" : [ "obj-11", 1 ],
					"hidden" : 0,
					"midpoints" : [  ]
				}

			}
, 			{
				"patchline" : 				{
					"source" : [ "obj-18", 0 ],
					"destination" : [ "obj-20", 1 ],
					"hidden" : 0,
					"midpoints" : [  ]
				}

			}
, 			{
				"patchline" : 				{
					"source" : [ "obj-29", 0 ],
					"destination" : [ "obj-4", 0 ],
					"hidden" : 0,
					"midpoints" : [  ]
				}

			}
, 			{
				"patchline" : 				{
					"source" : [ "obj-9", 0 ],
					"destination" : [ "obj-8", 0 ],
					"hidden" : 0,
					"midpoints" : [  ]
				}

			}
, 			{
				"patchline" : 				{
					"source" : [ "obj-8", 0 ],
					"destination" : [ "obj-7", 0 ],
					"hidden" : 0,
					"midpoints" : [  ]
				}

			}
, 			{
				"patchline" : 				{
					"source" : [ "obj-22", 0 ],
					"destination" : [ "obj-47", 1 ],
					"hidden" : 0,
					"midpoints" : [  ]
				}

			}
, 			{
				"patchline" : 				{
					"source" : [ "obj-47", 1 ],
					"destination" : [ "obj-45", 0 ],
					"hidden" : 0,
					"midpoints" : [  ]
				}

			}
, 			{
				"patchline" : 				{
					"source" : [ "obj-29", 0 ],
					"destination" : [ "obj-15", 0 ],
					"hidden" : 0,
					"midpoints" : [  ]
				}

			}
, 			{
				"patchline" : 				{
					"source" : [ "obj-15", 0 ],
					"destination" : [ "obj-14", 0 ],
					"hidden" : 0,
					"midpoints" : [  ]
				}

			}
, 			{
				"patchline" : 				{
					"source" : [ "obj-14", 0 ],
					"destination" : [ "obj-44", 0 ],
					"hidden" : 0,
					"midpoints" : [  ]
				}

			}
, 			{
				"patchline" : 				{
					"source" : [ "obj-13", 0 ],
					"destination" : [ "obj-15", 1 ],
					"hidden" : 0,
					"midpoints" : [  ]
				}

			}
, 			{
				"patchline" : 				{
					"source" : [ "obj-12", 0 ],
					"destination" : [ "obj-14", 1 ],
					"hidden" : 0,
					"midpoints" : [  ]
				}

			}
 ]
	}

}
