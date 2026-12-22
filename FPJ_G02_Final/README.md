# FPJ_G02 Library & Book Collection Ontology — วิธีใช้กับ Stardog

## ไฟล์ในชุดนี้

| ไฟล์ | ใช้ทำอะไร |
|---|---|
| `FPJ_G02_InstanceOWL.pdf` | ไฟล์ส่งงาน FPJ05: Instance Level, ตารางตัวอย่างข้อมูล และ OWL 3 คุณสมบัติ |
| `data/FPJ_G02_Studio_Import.trig` | ไฟล์นำเข้าไฟล์เดียว มีทั้ง schema และ instance แยก graph ไว้แล้ว |
| `data/FPJ_G02_schema.ttl` / `data/FPJ_G02_instances.ttl` | schema และ instance แยกไฟล์ (ใช้แทน .trig ได้) |
| `queries/CQ01.rq` – `CQ11.rq` | SPARQL ตาม Competency Questions ทั้ง 11 ข้อ |
| `diagnostics/*.rq` | query ตรวจว่านำเข้าครบ และ reasoning ทำงาน |
| `diagrams/FPJ_G02_InstanceOWL.drawio` | ภาพ Instance Level, ตาราง และ OWL ทั้ง 3 ข้อ (แก้ใน draw.io ได้) |
| `diagrams/FPJ_G02_Schema.drawio` | ภาพ Schema Level และ Class Hierarchy |
| `diagrams/*.png` | ภาพความละเอียดสูงสำหรับใส่สไลด์ |
| `DataDictionary.md` | คำอธิบายทุกคลาสและ property ตาม schema |
| `test/` | สคริปต์ทดสอบด้วย OWL 2 RL reasoner และผลที่ได้ |

## นำเข้าใน Stardog Studio

1. สร้าง database ใหม่ เช่น `g02library`
2. นำเข้า `data/FPJ_G02_Studio_Import.trig` (รูปแบบ TriG) ระบบจะใส่ schema ลง graph `tag:stardog:api:context:schema` และ instance ลง default graph ให้เอง
   ถ้าจะนำเข้าเป็น TTL แยก ให้ใส่ `FPJ_G02_schema.ttl` ใน graph `tag:stardog:api:context:schema` และ `FPJ_G02_instances.ttl` ใน default graph (เลือกวิธีใดวิธีหนึ่ง)
3. รัน `diagnostics/00` ต้องได้ 183 และ `diagnostics/01` ต้องได้ 138 ถ้าตัวเลขไม่ตรงแปลว่านำเข้าผิด graph
4. เปิด query ทีละไฟล์ รันตอนปิด Reasoning แล้วเปิด Reasoning รันซ้ำ เทียบกับตารางด้านล่าง
5. ASK ใน `diagnostics/02–04` ต้องได้ false ตอนปิด และ true ตอนเปิด Reasoning

สำคัญ: schema ต้องอยู่ใน graph `tag:stardog:api:context:schema` เท่านั้น ถ้าอยู่ใน default graph ตัว reasoner จะไม่เห็น axiom และผลตอนเปิด Reasoning จะไม่เปลี่ยน

CLI (ถ้าใช้)
```
stardog-admin db create -n g02library
stardog data add g02library data/FPJ_G02_Studio_Import.trig
stardog query execute g02library queries/CQ06.rq               # ปิด Reasoning
stardog query execute --reasoning g02library queries/CQ06.rq   # เปิด Reasoning
```

## ผลที่ควรได้

| CQ | ประเภท | ปิด Reasoning | เปิด Reasoning |
|---|---|---|---|
| 1 | Basic Query | 1 แถว | 1 แถว: เจ้าชายน้อย |
| 2 | Filter | 0 แถว | 2 แถว: พิมพ์ครั้งที่ 4 (2022), ครั้งที่ 3 (2009) |
| 3 | Multiple Conditions | 2 แถว | 2 แถว |
| 4 | Object Property Traversal | 1 แถว | 1 แถว: The MIT Press / A1 / ชั้น 3 / สำนักหอสมุด มหาวิทยาลัยขอนแก่น |
| 5 | Filter (String) | 0 แถว | 6 แถว: Introduction to Algorithms 3 ฉบับ, CACM และ 2 ฉบับวารสาร |
| 6 | Inverse | 0 แถว | 3 แถว: หนังสือที่ Charles Leiserson เขียน |
| 7 | Transitive | 1 แถว (3e) | 2 แถว (3e, 2e) |
| 8 | Inverse + Transitive | 0 แถว | 2 แถว (3e, 4e) |
| 9 | Symmetric | 0 แถว | 1 แถว: ThomasCormen |
| 10 | Inverse | 0 แถว | 2 แถว: CACM ปีที่ 67 ฉบับที่ 1 และ 2 |
| 11 | subClassOf (นับ) | 0 | 4 ฉบับพิมพ์ |

CQ1, CQ3 และ CQ4 ได้ผลเท่ากันทั้งสองแบบ เพราะ query ใช้คลาสและ property ที่กรอกไว้ตรง ๆ ส่วนข้ออื่นต้องอาศัย subClassOf หรือ OWL

## OWL ที่ใช้

| คุณสมบัติ | property | ข้อมูลที่กรอก | ระบบอนุมานได้ |
|---|---|---|---|
| Inverse | writtenBy ⇄ hasWritten, hasIssue ⇄ issueOf, hasEarlierEdition ⇄ hasLaterEdition | IntroToAlgorithms4e writtenBy CharlesLeiserson | CharlesLeiserson hasWritten IntroToAlgorithms4e |
| Transitive | hasEarlierEdition, hasLaterEdition | 4e → 3e และ 3e → 2e | 4e hasEarlierEdition 2e |
| Symmetric | hasCoAuthor | ThomasCormen hasCoAuthor CharlesLeiserson | CharlesLeiserson hasCoAuthor ThomasCormen |

## ที่มาของข้อมูล

ข้อมูลหนังสือ Introduction to Algorithms (ISBN จำนวนหน้า ปีที่พิมพ์), ผู้แต่ง, The MIT Press, ACM, วารสาร Communications of the ACM และที่อยู่กับเบอร์โทรของสำนักหอสมุด มหาวิทยาลัยขอนแก่น อ้างอิงข้อมูลจริง
รหัสชั้นวาง ชั้นของอาคาร โซน เลขเรียกหนังสือ จำนวนเล่ม และเวลาเปิดบริการ เป็นค่าที่กลุ่มกำหนดขึ้นเพื่อใช้ทดสอบ

ผลในตารางทดสอบด้วย OWL 2 RL reasoner (rdflib + owlrl) ผ่านทุกข้อ ควรรันซ้ำบน Stardog จริงและเก็บภาพหน้าจอไว้ใช้นำเสนอ
