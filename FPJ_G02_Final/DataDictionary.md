# Data Dictionary — FPJ_G02 Library & Book Collection Ontology

ถอดจาก `data/FPJ_G02_schema.ttl` โดยตรง (ชื่อ คลาสแม่ domain range และคุณสมบัติ OWL)

## Classes

| Class | ชื่อภาษาไทย | คำอธิบาย | subClassOf |
|---|---|---|---|
| Person | บุคคล | บุคคลที่มีส่วนร่วมในการสร้างสิ่งพิมพ์ | – |
| Author | ผู้แต่ง | ผู้แต่งหนังสือ | Person |
| Translator | ผู้แปล | ผู้แปลหนังสือจากภาษาต้นฉบับ | Person |
| Editor | บรรณาธิการ | บรรณาธิการผู้รับผิดชอบเนื้อหาวารสาร | Person |
| Publication | สิ่งพิมพ์ | สิ่งพิมพ์ที่เป็นทรัพยากรของห้องสมุด | – |
| Book | หนังสือ | หนังสือ 1 ฉบับพิมพ์ (1 เลข ISBN) ห้องสมุดลงรายการแยกตามฉบับพิมพ์ | Publication |
| Textbook | ตำราเรียน | ตำราเรียน | Book |
| Novel | นวนิยาย | นวนิยาย | Book |
| ReferenceBook | หนังสืออ้างอิง | หนังสืออ้างอิง ใช้ค้นคว้าภายในห้องสมุด จัดวางแยกโซน | Book |
| Dictionary | พจนานุกรม | พจนานุกรม | ReferenceBook |
| Encyclopedia | สารานุกรม | สารานุกรม | ReferenceBook |
| TranslatedBook | หนังสือแปล | หนังสือแปล (นิยามด้วย Equivalent Class: หนังสือที่มีผู้แปล) | Book |
| Journal | วารสาร | วารสาร ในระดับชื่อวารสาร (1 เลข ISSN) ที่ออกต่อเนื่องหลายฉบับ | Publication |
| JournalIssue | ฉบับวารสาร | วารสารแต่ละฉบับ ระบุด้วยปีที่ (Volume) และฉบับที่ (Issue) | Publication |
| Publisher | สำนักพิมพ์ | สำนักพิมพ์หรือหน่วยงานที่จัดพิมพ์ | – |
| Library | ห้องสมุด | ห้องสมุด | – |
| Shelf | ชั้นวาง | ชั้นวางทรัพยากรภายในห้องสมุด | – |

## Object Properties

| Property | ความหมาย | Domain | Range | คุณสมบัติ OWL |
|---|---|---|---|---|
| writtenBy | หนังสือเขียนโดยผู้แต่ง | Book | Author | inverseOf hasWritten |
| hasWritten | ผู้แต่งเขียนหนังสือ | Author | Book | inverse ของ writtenBy |
| translatedBy | หนังสือแปลโดยผู้แปล | Book | Translator | – |
| publishedBy | สิ่งพิมพ์จัดพิมพ์โดยสำนักพิมพ์ | Publication | Publisher | – |
| hasEarlierEdition | หนังสือมีฉบับพิมพ์ก่อนหน้า | Book | Book | TransitiveProperty, inverseOf hasLaterEdition |
| hasLaterEdition | หนังสือมีฉบับพิมพ์ใหม่กว่า | Book | Book | TransitiveProperty, inverse ของ hasEarlierEdition |
| hasIssue | วารสารมีฉบับ | Journal | JournalIssue | inverseOf issueOf |
| issueOf | ฉบับวารสารเป็นของวารสาร | JournalIssue | Journal | inverse ของ hasIssue |
| editedBy | วารสารมีบรรณาธิการ | Journal | Editor | – |
| locatedOn | สิ่งพิมพ์จัดวางอยู่บนชั้น | Publication | Shelf | – |
| belongsToLibrary | ชั้นวางอยู่ในห้องสมุด | Shelf | Library | – |
| hasCoAuthor | ผู้แต่งที่เคยเขียนหนังสือร่วมกัน | Author | Author | SymmetricProperty |

## Datatype Properties

| Property | ความหมาย | Domain | Range |
|---|---|---|---|
| title | ชื่อเรื่อง | Publication | xsd:string |
| language | ภาษาของสิ่งพิมพ์ | Publication | xsd:string |
| numberOfCopies | จำนวนเล่มที่ห้องสมุดมี | Publication | xsd:integer |
| classificationCode | เลขหมู่ DDC ของสิ่งพิมพ์ เช่น 005.1 | Publication | xsd:string |
| isbn | เลข ISBN ของฉบับพิมพ์ | Book | xsd:string |
| editionNumber | พิมพ์ครั้งที่ | Book | xsd:integer |
| publicationYear | ปีที่พิมพ์ (ค.ศ.) | Book | xsd:integer |
| pageCount | จำนวนหน้า | Book | xsd:integer |
| callNumber | เลขเรียกหนังสือ (ใช้หาตำแหน่งบนชั้น) | Book | xsd:string |
| issn | เลข ISSN ของวารสาร | Journal | xsd:string |
| frequency | กำหนดออก เช่น รายเดือน | Journal | xsd:string |
| startYear | ปีที่เริ่มพิมพ์ (ค.ศ.) | Journal | xsd:integer |
| volume | ปีที่ (Volume) | JournalIssue | xsd:integer |
| issueNumber | ฉบับที่ (Issue) | JournalIssue | xsd:integer |
| issueDate | วันที่ออกฉบับ | JournalIssue | xsd:date |
| fullName | ชื่อ-นามสกุลจริง | Person | xsd:string |
| birthYear | ปีเกิด (ค.ศ.) | Person | xsd:integer |
| nationality | สัญชาติ | Person | xsd:string |
| penName | นามปากกา | Author | xsd:string |
| publisherName | ชื่อสำนักพิมพ์ | Publisher | xsd:string |
| country | ประเทศที่ตั้ง | Publisher | xsd:string |
| city | เมืองที่ตั้ง | Publisher | xsd:string |
| foundedYear | ปีที่ก่อตั้ง (ค.ศ.) | Publisher | xsd:integer |
| website | เว็บไซต์ | Publisher | xsd:anyURI |
| libraryName | ชื่อห้องสมุด | Library | xsd:string |
| address | ที่อยู่ | Library | xsd:string |
| phoneNumber | เบอร์โทรศัพท์ | Library | xsd:string |
| openingHours | เวลาเปิด-ปิด | Library | xsd:string |
| shelfCode | รหัสชั้นวาง | Shelf | xsd:string |
| floor | ชั้นของอาคารที่ตั้งชั้นวาง | Shelf | xsd:integer |
| zone | โซนจัดวาง เช่น หนังสืออ้างอิง วารสาร | Shelf | xsd:string |
