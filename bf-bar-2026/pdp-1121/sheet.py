import urllib.request, io, sys
from PIL import Image, ImageDraw
sets = {
'blade': ['1_7fbd8d34-2c10-48fc-bcfb-b00b50dfbfab','2_a3a63c64-3884-4a7c-8adc-f95c92fcd0dd','3_f3d878d3-a4bb-4cc9-82df-f68e8eec3f61','10_9f03f10f-f2a9-45a5-8b33-2f4a2ba92cc0','12_05f8aa33-3d15-4f0a-883b-3ac5130ff7fe','13_c992d86a-cfac-47da-98d1-8921ac2c8504','4_0f5d6078-af78-4ed2-8574-6dc77522bc6f','9_75306612-b3aa-4a31-b46b-d506eb767256','5_bd399108-ec20-4625-b9e6-f79bc2b4f6a7','8_5567090c-ee83-4f7d-b28e-60a3a988ce2b'],
'mallet': ['11_7388f94c-c785-44c9-8e70-f0804515889e'.replace('c785-44c9-8e70-f0804515889e','c785-44c9-8e70-f0804515889e')],
}
