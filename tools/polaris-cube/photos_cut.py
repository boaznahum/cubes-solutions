"""Makes everything in photos/ white outside a box round the cube, and also the fingers that hold it, so that only the
cube and its table are left (Boaz, 2026-12-28: "Crop"). The size stays, because other tools hold points measured on these
photos in pixels. The same for the review sheets that show such photos.

    python3 tools/polaris-cube/photos_cut.py            # all photos of BOXES and HANDS, and SHEETS; a second run changes nothing more
    python3 tools/polaris-cube/photos_cut.py --check    # does each outline and point that a tool measured lie in its box?

A new photo: add its box (left, top, right, bottom), in thousandths of its width, and trace the fingers in HANDS, in its own
pixels: exact along the cube, generous elsewhere. What lies inside an outline of guides/polaris-cube/figures.py stays, but
for ON_CUBE. Needs Pillow and numpy."""
import glob
import os
import re
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
BOXES = {
    "case13-a-orange-and-blue-stars-yellow-star-on-white-face.jpg": (0, 231, 766, 1014),
    "case13-b-red-star-between-two-yellow-corners.jpg": (138, 317, 828, 972),
    "failed-alg-after-8-turns.jpg": (97, 369, 752, 1048),
    "failed-alg-before-white-top-orange-front.jpg": (190, 186, 828, 807),
    "leaves-10-own-corner-wrong-places-orange-green-yellow.jpg": (190, 379, 966, 1128),
    "leaves-11-0-before-correct-corner.jpg": (105, 272, 952, 1117),
    "leaves-11-2-after-up-twist.jpg": (76, 500, 845, 1331),
    "leaves-11-3-after-down.jpg": (234, 552, 1000, 1283),
    "leaves-11-4-after-second-twist.jpg": (0, 545, 1000, 1331),
    "leaves-11-5-after-up.jpg": (241, 379, 1000, 1276),
    "leaves-11-6-after-third-twist.jpg": (7, 455, 862, 1283),
    "leaves-11-7-after-down-result.jpg": (179, 300, 1000, 1152),
    "leaves-12-own-leaf-in-wrong-place.jpg": (131, 14, 931, 783),
    "leaves-1a-case.jpg": (310, 28, 1000, 766),
    "leaves-1b-case.jpg": (362, 7, 1000, 828),
    "leaves-2-three-corners.jpg": (293, 166, 1000, 855),
    "leaves-3-source-corner-twisted.jpg": (207, 86, 948, 869),
    "leaves-4-target-corner-twisted-blue-in-front.jpg": (52, 14, 910, 807),
    "leaves-5-after-right-up.jpg": (190, 59, 1000, 855),
    "leaves-6-source-corner-twisted-again.jpg": (241, 0, 1000, 724),
    "leaves-7-after-right-down-leaf-home.jpg": (86, 0, 966, 690),
    "leaves-8-second-example-orange-star.jpg": (0, 283, 828, 1245),
    "leaves-9a-example2-start-orange-star.jpg": (17, 397, 628, 1014),
    "leaves-9b-example2-before-turn-blue-star-at-source.jpg": (172, 593, 800, 1197),
    "leaves-9c-example2-after-turn-white-star-at-source.jpg": (234, 621, 707, 1083),
    "leaves-9d-example2-source-twisted.jpg": (293, 621, 745, 1083),
    "leaves-9e-example2-turned-back-leaf-at-target.jpg": (259, 679, 697, 1080),
    "midturn-1-red-star-side.jpg": (110, 203, 931, 1000),
    "midturn-2-yellow-star-front.jpg": (97, 317, 845, 1131),
    "result-1-green-and-orange-star.jpg": (76, 234, 1000, 1166),
    "result-2-orange-star-on-yellow-face.jpg": (28, 517, 793, 1331),
    "result-3-white-star-on-orange-face.jpg": (138, 303, 945, 1145),
    "result-4-yellow-star-on-white-face.jpg": (0, 255, 986, 1328),
    "run2-before-1-orange-star-in-front.jpg": (97, 276, 848, 1021),
    "run2-before-2-hold-white-face-in-front.jpg": (0, 207, 834, 1069),
    "run2-result-stars-solved.jpg": (41, 531, 772, 1262),
    "run2-turning-position-right-and-left-corners.jpg": (10, 428, 772, 1200),
    "start-cube-red-blue.jpg": (0, 283, 917, 1152),
    "start-cube-white-red-green.jpg": (0, 283, 834, 1100),
    "start-turning-blue.jpg": (10, 428, 966, 1324),
    "start-turning-orange.jpg": (0, 228, 707, 1097),
    "start-turning-red.jpg": (0, 334, 883, 1255),
    "start-turning-white.jpg": (0, 345, 759, 1200),
    "start-turning-yellow.jpg": (0, 283, 952, 1200),
}


HANDS = {
    "case13-a-orange-and-blue-stars-yellow-star-on-white-face.jpg": [[(-4, 135), (228, 135), (247, 166), (245, 184), (231, 202), (213, 225), (183, 228), (171, 238), (147, 268), (75, 273), (73, 285), (81, 325), (82, 351), (43, 333), (27, 386), (7, 464), (54, 503), (90, 531), (125, 515), (125, 541), (158, 539), (174, 587), (231, 612), (-4, 612)], [(231, 612), (283, 579), (295, 551), (328, 549), (343, 612)]],
    "case13-b-red-star-between-two-yellow-corners.jpg": [[(79, 259), (169, 255), (168, 264), (176, 299), (146, 304), (149, 312), (163, 332), (128, 347), (113, 376), (94, 413), (139, 461), (171, 493), (194, 469), (213, 519), (221, 527), (277, 510), (311, 528), (317, 519), (354, 519), (375, 532), (387, 556), (387, 587), (79, 587)]],
    "failed-alg-after-8-turns.jpg": [[(54, 268), (113, 262), (82, 336), (64, 375), (110, 404), (113, 443), (74, 467), (67, 485), (84, 530), (126, 613), (218, 619), (252, 585), (275, 591), (296, 583), (309, 562), (340, 552), (372, 552), (401, 569), (415, 590), (416, 633), (54, 633)]],
    "failed-alg-before-white-top-orange-front.jpg": [[(251, 108), (342, 108), (351, 125), (335, 126), (318, 147), (301, 138), (283, 139), (274, 150), (251, 128)], [(110, 127), (163, 126), (153, 137), (139, 205), (127, 247), (158, 250), (118, 300), (161, 362), (161, 372), (131, 375), (153, 416), (178, 488), (110, 488)], [(110, 108), (207, 108), (207, 126), (163, 128), (110, 129)], [(227, 488), (232, 478), (261, 469), (281, 459), (306, 477), (328, 459), (360, 469), (418, 477), (428, 481), (428, 488)], [(458, 246), (491, 275), (489, 287), (454, 339), (464, 363), (449, 408), (448, 437), (429, 476), (429, 488), (501, 488), (501, 221)], [(205, 108), (252, 108), (251, 128), (206, 125)]],
    "leaves-10-own-corner-wrong-places-orange-green-yellow.jpg": [[(110, 223), (126, 223), (311, 257), (338, 269), (281, 302), (293, 335), (228, 338), (223, 346), (226, 388), (198, 415), (179, 407), (161, 454), (131, 526), (183, 574), (222, 609), (242, 588), (281, 609), (293, 660), (362, 636), (365, 664), (407, 670), (401, 681), (110, 681)], [(126, 223), (186, 223), (320, 252), (344, 264), (341, 272), (311, 260)], [(406, 670), (425, 681), (425, 681), (401, 681)]],
    "leaves-11-0-before-correct-corner.jpg": [[(59, 170), (239, 170), (277, 207), (219, 238), (232, 274), (183, 280), (187, 303), (141, 306), (138, 345), (115, 342), (96, 394), (73, 453), (128, 557), (154, 541), (161, 555), (206, 567), (216, 629), (252, 632), (317, 646), (330, 658), (324, 674), (59, 674)], [(314, 648), (361, 658), (361, 674), (314, 674)], [(232, 168), (258, 168), (283, 202), (277, 211)]],
    "leaves-11-2-after-up-twist.jpg": [[(42, 329), (198, 342), (214, 370), (214, 393), (200, 409), (139, 386), (132, 393), (116, 450), (84, 473), (72, 452), (42, 454)], [(42, 692), (72, 685), (68, 709), (113, 725), (113, 762), (121, 791), (126, 803), (42, 803)]],
    "leaves-11-3-after-down.jpg": [[(136, 355), (341, 360), (355, 393), (346, 405), (329, 417), (284, 401), (276, 417), (264, 461), (234, 446), (220, 455), (152, 540), (208, 617), (243, 629), (261, 661), (267, 708), (284, 764), (284, 774), (136, 774)], [(284, 774), (341, 762), (370, 756), (391, 741), (397, 733), (435, 745), (458, 774)], [(397, 734), (456, 747), (476, 774), (397, 774)]],
    "leaves-11-4-after-second-twist.jpg": [[(-4, 346), (100, 344), (292, 354), (305, 369), (319, 400), (319, 415), (292, 435), (208, 433), (202, 442), (188, 487), (162, 477), (127, 477), (100, 508), (29, 589), (100, 754), (158, 731), (185, 781), (178, 803), (-4, 803)]],
    "leaves-11-5-after-up.jpg": [[(141, 248), (338, 272), (347, 296), (335, 317), (256, 306), (249, 313), (235, 386), (211, 396), (186, 369), (141, 420)], [(141, 590), (207, 600), (211, 621), (190, 636), (235, 652), (235, 690), (256, 733), (338, 728), (366, 742), (383, 745), (401, 728), (425, 723), (463, 749), (463, 770), (141, 770)], [(141, 234), (283, 256), (342, 267), (342, 275), (141, 255)]],
    "leaves-11-6-after-third-twist.jpg": [[(0, 280), (43, 278), (149, 287), (218, 320), (222, 345), (221, 362), (185, 398), (145, 395), (139, 405), (139, 441), (122, 444), (93, 424), (63, 470), (17, 543), (93, 651), (142, 628), (162, 664), (168, 730), (201, 733), (234, 720), (247, 741), (313, 751), (346, 760), (353, 774), (0, 774)], [(333, 754), (366, 758), (370, 774), (333, 774)], [(213, 316), (226, 310), (223, 324)]],
    "leaves-11-7-after-down-result.jpg": [[(103, 176), (310, 176), (331, 209), (326, 229), (317, 249), (274, 275), (271, 318), (209, 321), (199, 344), (205, 409), (199, 413), (159, 388), (140, 436), (103, 521), (205, 619), (245, 576), (235, 616), (274, 625), (294, 686), (369, 678), (402, 684), (402, 695), (103, 695)], [(309, 176), (322, 176), (338, 209), (328, 232)], [(369, 679), (410, 683), (410, 695), (369, 695)]],
    "leaves-12-own-leaf-in-wrong-place.jpg": [[(75, 100), (202, 100), (233, 426), (399, 426), (547, 396), (563, 474), (75, 474)]],
    "leaves-1a-case.jpg": [[(182, 94), (345, 26), (317, 68), (310, 99), (295, 108), (294, 136), (300, 154), (270, 154), (271, 168), (285, 186), (243, 215), (191, 271), (217, 329), (243, 328), (283, 329), (300, 341), (319, 374), (327, 375), (334, 430), (405, 450), (450, 443), (459, 464), (182, 464)]],
    "leaves-1b-case.jpg": [[(213, 0), (280, 0), (331, 80), (366, 130), (370, 149), (366, 162), (331, 180), (287, 182), (275, 173), (274, 194), (287, 241), (290, 257), (271, 263), (241, 250), (233, 295), (225, 380), (279, 413), (321, 436), (347, 418), (343, 437), (375, 440), (400, 479), (426, 488), (432, 501), (213, 501)]],
    "leaves-2-three-corners.jpg": [[(172, 137), (297, 105), (298, 116), (285, 165), (277, 214), (244, 225), (244, 239), (249, 247), (219, 282), (183, 326), (225, 377), (260, 402), (260, 413), (290, 413), (312, 459), (331, 507), (393, 491), (399, 517), (172, 517)], [(306, 96), (388, 96), (388, 123), (339, 113), (301, 107)]],
    "leaves-3-source-corner-twisted.jpg": [[(120, 97), (300, 77), (286, 106), (271, 109), (257, 148), (253, 179), (217, 184), (217, 193), (229, 207), (202, 211), (130, 297), (202, 377), (220, 389), (223, 406), (253, 406), (259, 449), (298, 514), (322, 510), (322, 525), (120, 525)], [(297, 515), (377, 500), (383, 525), (297, 525)]],
    "leaves-4-target-corner-twisted-blue-in-front.jpg": [[(27, 120), (117, 97), (133, 145), (107, 153), (104, 160), (117, 190), (64, 196), (54, 239), (41, 285), (130, 391), (156, 417), (170, 436), (242, 421), (282, 450), (305, 440), (355, 473), (388, 488), (27, 488)], [(282, 450), (305, 440), (331, 444), (351, 458), (362, 479), (368, 488), (282, 488)]],
    "leaves-5-after-right-up.jpg": [[(110, 31), (313, 31), (316, 61), (285, 61), (245, 97), (234, 141), (234, 175), (198, 197), (188, 183), (164, 228), (120, 315), (236, 376), (226, 415), (267, 409), (292, 477), (307, 507), (363, 510), (363, 517), (110, 517)]],
    "leaves-6-source-corner-twisted-again.jpg": [[(141, -4), (335, -4), (326, 3), (279, 38), (297, 76), (238, 82), (237, 105), (221, 111), (220, 128), (227, 169), (209, 169), (185, 156), (165, 204), (141, 274), (192, 327), (224, 365), (253, 344), (253, 365), (285, 373), (300, 421), (320, 427), (326, 438), (141, 438)], [(319, 428), (355, 422), (409, 427), (409, 438), (319, 438)]],
    "leaves-7-after-right-down-leaf-home.jpg": [[(48, 91), (120, 88), (116, 105), (137, 130), (86, 135), (74, 190), (60, 244), (164, 345), (191, 318), (218, 384), (282, 359), (333, 384), (309, 393), (350, 392), (445, 408), (448, 418), (48, 418)], [(48, -4), (130, -4), (128, 20), (86, 49), (48, 79)]],
    "leaves-8-second-example-orange-star.jpg": [[(-4, 166), (252, 166), (252, 251), (192, 251), (192, 599), (333, 629), (340, 751), (-4, 751)]],
    "leaves-9a-example2-start-orange-star.jpg": [[(6, 243), (129, 245), (174, 257), (134, 285), (111, 307), (121, 347), (98, 340), (97, 364), (62, 361), (46, 390), (17, 440), (55, 494), (74, 520), (95, 516), (112, 523), (140, 518), (128, 565), (214, 604), (269, 575), (285, 580), (280, 612), (6, 612)]],
    "leaves-9b-example2-before-turn-blue-star-at-source.jpg": [[(99, 352), (308, 352), (308, 433), (200, 433), (224, 675), (296, 694), (296, 722), (99, 722)]],
    "leaves-9c-example2-after-turn-white-star-at-source.jpg": [[(136, 369), (282, 369), (282, 439), (213, 439), (231, 584), (293, 621), (293, 654), (136, 654)]],
    "leaves-9d-example2-source-twisted.jpg": [[(172, 409), (299, 409), (299, 455), (247, 455), (247, 579), (354, 600), (354, 654), (172, 654)]],
    "leaves-9e-example2-turned-back-leaf-at-target.jpg": [[(151, 427), (233, 427), (233, 596), (357, 596), (357, 652), (151, 652)]],
    "midturn-1-red-star-side.jpg": [[(95, 179), (464, 179), (464, 211), (440, 240), (445, 278), (421, 278), (364, 297), (298, 306), (246, 354), (265, 418), (222, 441), (232, 472), (184, 462), (156, 524), (113, 619), (189, 709), (241, 769), (284, 714), (298, 770), (317, 818), (421, 789), (450, 818), (431, 875), (445, 884), (445, 904), (95, 904)]],
    "midturn-2-yellow-star-front.jpg": [[(83, 281), (360, 281), (397, 379), (383, 407), (345, 386), (327, 388), (172, 388), (162, 407), (190, 511), (198, 590), (143, 623), (153, 642), (190, 666), (162, 698), (120, 802), (98, 858), (228, 915), (303, 945), (313, 910), (364, 915), (411, 990), (423, 995), (423, 1022), (83, 1022)]],
    "result-1-green-and-orange-star.jpg": [[(42, 136), (161, 147), (161, 153), (121, 233), (98, 305), (93, 314), (57, 413), (71, 470), (103, 542), (121, 607), (161, 696), (233, 657), (333, 614), (376, 601), (427, 621), (430, 657), (412, 704), (42, 704)]],
    "result-2-orange-star-on-yellow-face.jpg": [[(13, 373), (152, 373), (249, 661), (330, 803), (13, 803)], [(393, 636), (437, 636), (437, 705), (393, 705)]],
    "result-3-white-star-on-orange-face.jpg": [[(79, 286), (109, 234), (135, 208), (161, 205), (180, 211), (203, 247), (216, 279), (220, 324), (206, 376), (187, 402), (148, 467), (112, 506), (93, 545), (79, 551)], [(79, 570), (102, 583), (135, 625), (157, 638), (177, 668), (193, 682), (284, 668), (336, 655), (368, 661), (397, 674), (400, 691), (79, 691)], [(79, 548), (97, 556), (104, 588), (79, 575)]],
    "result-4-yellow-star-on-white-face.jpg": [[(-4, 149), (144, 149), (153, 186), (144, 227), (124, 248), (74, 260), (-4, 285)], [(-4, 549), (17, 566), (41, 698), (66, 793), (206, 780), (268, 776), (272, 801), (-4, 801)]],
    "run2-before-1-orange-star-in-front.jpg": [[(462, 484), (471, 513), (466, 536), (443, 553), (448, 524), (457, 501)], [(54, 374), (67, 383), (70, 449), (87, 559), (90, 597), (197, 602), (255, 605), (428, 609), (422, 617), (54, 617)]],
    "run2-before-2-hold-white-face-in-front.jpg": [[(252, 561), (451, 561), (451, 645), (252, 645)], [(-4, 522), (40, 522), (40, 601), (278, 628), (278, 645), (-4, 645)]],
    "run2-result-stars-solved.jpg": [[(21, 315), (95, 315), (76, 361), (60, 395), (53, 409), (33, 465), (47, 577), (59, 645), (69, 695), (115, 684), (165, 673), (199, 674), (233, 690), (252, 712), (262, 735), (258, 761), (21, 761)]],
    "run2-turning-position-right-and-left-corners.jpg": [[(2, 322), (125, 322), (125, 542), (2, 542)], [(2, 625), (410, 625), (410, 724), (2, 724)], [(2, 310), (89, 288), (134, 282), (42, 325), (2, 334)], [(2, 536), (18, 536), (30, 631), (2, 631)]],
    "start-cube-red-blue.jpg": [[(-4, 184), (102, 183), (99, 191), (67, 262), (42, 322), (4, 410), (8, 466), (34, 547), (44, 565), (74, 685), (130, 695), (183, 653), (268, 642), (310, 640), (346, 653), (360, 695), (-4, 695)]],
    "start-cube-white-red-green.jpg": [[(-4, 247), (160, 247), (301, 580), (301, 664), (-4, 664)]],
    "start-turning-blue.jpg": [[(2, 294), (58, 286), (54, 294), (17, 456), (50, 485), (61, 533), (10, 596), (2, 654), (32, 743), (72, 772), (161, 798), (2, 798)], [(197, 279), (227, 278), (256, 283), (275, 294), (264, 316), (212, 286)], [(241, 798), (271, 728), (333, 735), (359, 776), (381, 787), (374, 798)]],
    "start-turning-orange.jpg": [[(120, 133), (190, 133), (194, 144), (120, 142)], [(-4, 551), (77, 650), (187, 635), (207, 595), (234, 601), (257, 608), (267, 595), (334, 591), (327, 615), (304, 629), (267, 625), (220, 621), (134, 662), (-4, 662)]],
    "start-turning-red.jpg": [[(-4, 196), (234, 196), (248, 246), (227, 217), (64, 218), (35, 313), (27, 376), (74, 420), (27, 434), (71, 466), (-4, 501)], [(-4, 679), (113, 710), (184, 693), (234, 675), (284, 669), (333, 682), (369, 710), (386, 749), (386, 757), (-4, 757)]],
    "start-turning-white.jpg": [[(-4, 704), (39, 684), (99, 671), (184, 671), (224, 681), (270, 707), (309, 710), (316, 724), (-4, 724)], [(220, 675), (276, 694), (329, 708), (358, 717), (355, 724), (309, 724), (263, 711)]],
    "start-turning-yellow.jpg": [[(-4, 294), (37, 283), (15, 360), (44, 412), (62, 434), (37, 474), (40, 488), (7, 507), (-4, 507)], [(-4, 521), (26, 639), (40, 708), (102, 690), (190, 653), (256, 639), (322, 649), (366, 660), (388, 682), (388, 724), (-4, 724)]],
}
ON_CUBE = {
    "leaves-8-second-example-orange-star.jpg": [[(-4, 325), (36, 328), (33, 342), (11, 343), (9, 360), (-4, 371)], [(-4, 379), (16, 382), (26, 401), (-4, 441)]],
    "leaves-9e-example2-turned-back-leaf-at-target.jpg": [[(303, 596), (324, 604), (339, 613), (352, 626), (358, 638), (357, 643)]],
}
KEEP = {                                                    # thin edges of the cube with a point of SPOTS in photo_drawn.py
    "leaves-9d-example2-source-twisted.jpg": [[(338, 599), (361, 603), (361, 607), (344, 608), (338, 604)]],
    "leaves-9e-example2-turned-back-leaf-at-target.jpg": [[(236, 594), (240, 594), (250, 613), (241, 613)]],
}

# The review sheets with photos: (photo, x and y scale, its corner on the sheet, the part of the sheet that shows it).
REST = ("start-cube-red-blue.jpg", 810 / 600, 800 / 570, 0, 70 - 150 * 800 / 570, (0, 70, 810, 870))
YELLOW = ("start-turning-yellow.jpg", 810 / 600, 800 / 600, 0, 890 - 150 * 800 / 600, (0, 890, 810, 1690))
MIDTURN = ("midturn-2-yellow-star-front.jpg", 810 / 740, 800 / 780, -60 * 810 / 740, 890 - 260 * 800 / 780, (0, 890, 810, 1690))
SHEETS = {
    "01-photos-vs-model.jpg": [("start-turning-yellow.jpg", 0.84, 0.84, 9.7, -123.9, (10, 20, 490, 500)),
                               ("start-cube-white-red-green.jpg", 0.96, 0.96, 510, -141.3, (510, 20, 990, 500)),
                               ("result-2-orange-star-on-yellow-face.jpg", 0.98, 0.98, 1007.6, -293.4, (1008, 20, 1490, 500)),
                               ("result-3-white-star-on-orange-face.jpg", 0.95, 0.95, 1441.2, -162.6, (1500, 20, 1990, 500))],
    "22-real-and-ours.jpg": [REST, MIDTURN], "25-rest-rough.jpg": [REST], "25-rest-NEW.jpg": [REST], "26-rest-NEW-2.jpg": [REST],
    **{n: [REST, YELLOW] for n in ("26-rest-and-twisted-NEW.jpg", "27-NEW-3.jpg", "28-NEW-4.jpg", "29-NEW-5.jpg", "30-NEW-6.jpg")},
}


def box(name, im):
    return tuple(min(m, round(v * im.width / 1000)) for v, m in zip(BOXES[name], (im.width, im.height) * 2))


def hand(name, size):
    """White where the hand is."""
    sys.path.insert(0, os.path.join(HERE, "..", "..", "guides", "polaris-cube"))
    from figures import OUTLINES
    k, (w, h) = 4, size
    mask = Image.new("L", (w * k, h * k), 0)
    d = ImageDraw.Draw(mask)
    for polygons, ink in ((HANDS.get(name, []), 255), ([OUTLINES[name]] if name in OUTLINES else [], 0), (ON_CUBE.get(name, []), 255), (KEEP.get(name, []), 0)):
        for p in polygons:
            d.polygon([(x * k, y * k) for x, y in p], fill=ink)
    return mask.resize(size, Image.LANCZOS)


def save(path, im, out):
    """Only if something changes that can be seen: saving a JPEG again and again makes it worse."""
    a, b = (np.asarray(i.filter(ImageFilter.BoxBlur(2)), int) for i in (im, out))
    if np.abs(a - b).max() > 40:
        out.save(path, quality=95, subsampling=0)
        print("cut", os.path.basename(path))


def cut():
    for name in BOXES:
        path = os.path.join(HERE, "photos", name)
        im = Image.open(path).convert("RGB")
        b, out = box(name, im), Image.new("RGB", im.size, "white")
        out.paste(im.crop(b), b[:2])
        out.paste("white", mask=hand(name, im.size))
        save(path, im, out)
    for sheet, photos in SHEETS.items():
        path = os.path.join(HERE, "review", sheet)
        im = Image.open(path).convert("RGB")
        out = im.copy()
        for name, sx, sy, ox, oy, part in photos:           # white outside the photo's box too: older sheets show more of it
            photo = Image.open(os.path.join(HERE, "photos", name))
            mask = Image.new("L", photo.size, 255)
            b = box(name, photo)
            mask.paste(hand(name, photo.size).crop(b), b[:2])
            size = (part[2] - part[0], part[3] - part[1])
            mask = mask.transform(size, Image.AFFINE, (1 / sx, 0, (part[0] - ox) / sx, 0, 1 / sy, (part[1] - oy) / sy), Image.BICUBIC, fillcolor=255)
            out.paste("white", part, mask)
        save(path, im, out)


def check():
    """Reads the tools as text: a photo's name, then the points (x, y) or ("NAME", x, y) up to the next photo."""
    bad = 0
    for tool in glob.glob(os.path.join(HERE, "*.py")) + [os.path.join(HERE, "..", "..", "guides", "polaris-cube", "figures.py")]:
        if os.path.samefile(tool, __file__):
            continue
        parts = re.split(r'"([\w-]+\.jpg)"', open(tool, encoding="utf-8").read())
        for name, text in zip(parts[1::2], parts[2::2]):
            if name not in BOXES:
                continue
            text = text.split("\n\n")[0]
            points = [(int(x), int(y)) for x, y in re.findall(r"\((?:\"[\w-]+\", )?(\d+), (\d+)\)", text)]
            a, b, c, d = box(name, Image.open(os.path.join(HERE, "photos", name)))
            out = [p for p in points if not (a - 2 <= p[0] <= c + 2 and b - 2 <= p[1] <= d + 2)]
            bad += len(out)
            print(f"{os.path.basename(tool)} {name}: {len(points)} points" + (f", OUTSIDE {(a, b, c, d)}: {out}" if out else ""))
    print("WRONG" if bad else "ok: every measured point is in its box")
    return bad


if __name__ == "__main__":
    sys.exit(1 if check() else 0) if "--check" in sys.argv else cut()
