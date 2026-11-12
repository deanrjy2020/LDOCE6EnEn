# TODO 13: repeated-text audit

Audit date: 2026-11-12. Source: [forum post 93](https://forum.freemdict.com/t/topic/24705/93), retrieved through [topic page 5](https://forum.freemdict.com/t/topic/24705?page=5).

The forum lists 357 historical regex strings, not 357 confirmed errors. This review checks their types against the maintained source after the ten age corrections. Case variants and repeated copies are not separate editorial decisions. Counts below are current source occurrences, including copies in different records and multiple copies in one record.

## Incremental maintenance

- Treat this file as a remaining-work queue. Fix one independently reviewable issue per change, including its synchronized copies. Prefer a few records and a small body diff; split unrelated sentences even when they share a repeated word.
- Complete the risk-based tests, fresh build and diff review for each fix. Remove the completed context from both the summary table and the appendix, and update remaining counts and record links. Keep completed-fix evidence in docs/VALIDATION.md and release_notes.txt, not in this queue.
- Do not delete unresolved candidates merely to finish the queue. Resolve them with evidence or record an explicit keep/defer decision in the appropriate permanent documentation. Once no work remains, remove this file.
- Source links and context tables below are the tracked details. Generated files under build/ are optional investigation artifacts, not prerequisites for future fixes. Re-run lookup and corpus searches before editing because source line numbers can move.

## Recommended scope

- 460 occurrences in 355 records: delete a duplicated word or phrase in the selected contexts, covering 59 normalized repetition types.
- 15 occurrences in 14 records: substitute the intended word, covering six context groups. Deleting one copy would leave a defective sentence.
- Together: 475 occurrences in 368 records. These are source-review recommendations, not applied fixes or publisher-verified corrections.
- Separately found: 17 occurrences of two additional clear repetition types not listed in post 93.
- Original baseline remains the 2024.02.02 MDX recorded in config/baseline.json. No dictionary body, manifest, key, ID, shard, version or checksum was changed by this audit. No build or reader check was run for this documentation-only review.
- The existing staged TODO 13 work was preserved. This audit does not establish that all other corpus text is correct. Do not globally replace any repeated word, including the types listed below.

## Delete only the reviewed duplicates

The table gives the complete recommended inventory by repetition type. Links identify each affected record and a representative source line. Some records have several affected copies; the count includes all copies.

| Repetition | Occurrences | Affected records |
| --- | ---: | --- |
| `a a` | 16 | [curl (r010831)](../dictionary/entries/part-116.txt#L3312), [depend (r011930)](../dictionary/entries/part-127.txt#L10136), [kiss (r025299)](../dictionary/entries/part-271.txt#L2544), [linger (r026567)](../dictionary/entries/part-284.txt#L10729), [lingering (r026569)](../dictionary/entries/part-284.txt#L11187), [lingeringly (r026570)](../dictionary/entries/part-284.txt#L11327), [long (r026939)](../dictionary/entries/part-288.txt#L14483), [maker (r027666)](../dictionary/entries/part-296.txt#L8745), [pond (r035554)](../dictionary/entries/part-376.txt#L5405), [proposition (r036772)](../dictionary/entries/part-390.txt#L12141), [propositional (r036774)](../dictionary/entries/part-390.txt#L13010), [reputation (r038759)](../dictionary/entries/part-413.txt#L15620), [slight (r042755)](../dictionary/entries/part-457.txt#L14121) |
| `about about` | 15 | [choose (r007775)](../dictionary/entries/part-078.txt#L12532), [choosy (r007776)](../dictionary/entries/part-078.txt#L12928), [experience (r015675)](../dictionary/entries/part-170.txt#L13507), [fussily (r018288)](../dictionary/entries/part-200.txt#L2136), [fussiness (r018289)](../dictionary/entries/part-200.txt#L2282), [fussy (r018291)](../dictionary/entries/part-200.txt#L2437), [lack (r025546)](../dictionary/entries/part-273.txt#L3122), [particular (r033596)](../dictionary/entries/part-355.txt#L18496), [picky (r034712)](../dictionary/entries/part-367.txt#L1204), [selective (r041154)](../dictionary/entries/part-439.txt#L13271), [selectively (r041155)](../dictionary/entries/part-439.txt#L13440), [selectivity (r041156)](../dictionary/entries/part-439.txt#L13609), [shop (r041968)](../dictionary/entries/part-448.txt#L11406) |
| `about editorial about editorial` | 1 | [coupon (r010161)](../dictionary/entries/part-107.txt#L18137) |
| `after after` | 5 | [free (r017811)](../dictionary/entries/part-195.txt#L3953), [walk (r050813)](../dictionary/entries/part-544.txt#L12022) |
| `an an` | 1 | [unparalleled (r049519)](../dictionary/entries/part-532.txt#L1359) |
| `and and` | 9 | [bounce (r005154)](../dictionary/entries/part-050.txt#L20921), [debate (r011406)](../dictionary/entries/part-121.txt#L11327), [lariat (r025766)](../dictionary/entries/part-274.txt#L17265), [Mingus, Charles (r029231)](../dictionary/entries/part-310.txt#L20411), [rage (r037659)](../dictionary/entries/part-400.txt#L8891), [target (r046342)](../dictionary/entries/part-499.txt#L834), [whip (r051600)](../dictionary/entries/part-552.txt#L18152) |
| `apparent apparent` | 1 | [high (r021308)](../dictionary/entries/part-233.txt#L8186) |
| `are are` | 3 | [along (r001216)](../dictionary/entries/part-012.txt#L14029), [big (r004083)](../dictionary/entries/part-040.txt#L16455), [move (r030141)](../dictionary/entries/part-319.txt#L11531) |
| `as as` | 1 | [opportunity (r032452)](../dictionary/entries/part-343.txt#L8777) |
| `at at` | 2 | [employee (r014711)](../dictionary/entries/part-159.txt#L9809), [newscast (r031057)](../dictionary/entries/part-328.txt#L18099) |
| `be be` | 5 | [phase (r034503)](../dictionary/entries/part-365.txt#L3594), [solid (r043352)](../dictionary/entries/part-463.txt#L17737), [solidly (r043359)](../dictionary/entries/part-463.txt#L19339), [solidness (r043360)](../dictionary/entries/part-463.txt#L20263) |
| `been been` | 5 | [bloc (r004559)](../dictionary/entries/part-045.txt#L10230), [city (r008008)](../dictionary/entries/part-080.txt#L11297), [limit (r026503)](../dictionary/entries/part-283.txt#L14811), [Soviet (r043618)](../dictionary/entries/part-466.txt#L21663), [stalemate (r044295)](../dictionary/entries/part-474.txt#L4433) |
| `before reaching before reaching` | 1 | [chap (r007313)](../dictionary/entries/part-074.txt#L3626) |
| `but but` | 6 | [although (r001258)](../dictionary/entries/part-013.txt#L956), [but (r006064)](../dictionary/entries/part-060.txt#L6830), [however (r022050)](../dictionary/entries/part-240.txt#L8187), [nevertheless (r030997)](../dictionary/entries/part-328.txt#L9301), [whereas (r051566)](../dictionary/entries/part-552.txt#L13745) |
| `can can` | 16 | [devoted (r012233)](../dictionary/entries/part-130.txt#L13604), [devotedly (r012234)](../dictionary/entries/part-130.txt#L13854), [faithful (r016021)](../dictionary/entries/part-175.txt#L2305), [faithfulness (r016023)](../dictionary/entries/part-175.txt#L2735), [loyal (r027204)](../dictionary/entries/part-291.txt#L19491), [loyally (r027207)](../dictionary/entries/part-291.txt#L20006), [patriotic (r033757)](../dictionary/entries/part-358.txt#L3508), [patriotism (r033758)](../dictionary/entries/part-358.txt#L3605), [staunch (r044507)](../dictionary/entries/part-476.txt#L19369), [staunchly (r044508)](../dictionary/entries/part-476.txt#L19875), [staunchness (r044509)](../dictionary/entries/part-476.txt#L20022), [steadfast (r044521)](../dictionary/entries/part-477.txt#L4252), [steadfastly (r044522)](../dictionary/entries/part-477.txt#L4366), [steadfastness (r044523)](../dictionary/entries/part-477.txt#L4480) |
| `details details` | 10 | [advance (r000621)](../dictionary/entries/part-007.txt#L6269), [book (r004975)](../dictionary/entries/part-049.txt#L3812), [booking (r004987)](../dictionary/entries/part-049.txt#L5508), [plan (r035047)](../dictionary/entries/part-370.txt#L15404), [planning (r035069)](../dictionary/entries/part-371.txt#L460), [warn (r050955)](../dictionary/entries/part-546.txt#L2655), [warning (r050958)](../dictionary/entries/part-546.txt#L3595) |
| `for for` | 12 | [breakthrough (r005390)](../dictionary/entries/part-053.txt#L9782), [consult (r009519)](../dictionary/entries/part-099.txt#L14668), [consultation (r009522)](../dictionary/entries/part-099.txt#L16052), [cure (r010823)](../dictionary/entries/part-116.txt#L559), [cut (r010903)](../dictionary/entries/part-117.txt#L3941), [pay (r033803)](../dictionary/entries/part-358.txt#L18572), [public (r036995)](../dictionary/entries/part-393.txt#L5537), [technological (r046551)](../dictionary/entries/part-501.txt#L11174), [technologically (r046552)](../dictionary/entries/part-501.txt#L11686) |
| `for literature for literature` | 1 | [Neruda, Pablo (r030921)](../dictionary/entries/part-327.txt#L4953) |
| `from from` | 9 | [arise (r002106)](../dictionary/entries/part-020.txt#L13263), [because (r003642)](../dictionary/entries/part-036.txt#L11634), [come (r008828)](../dictionary/entries/part-089.txt#L11254), [consequent (r009427)](../dictionary/entries/part-098.txt#L11867), [preview (r036306)](../dictionary/entries/part-384.txt#L5087), [product (r036559)](../dictionary/entries/part-387.txt#L10966), [result (r038921)](../dictionary/entries/part-416.txt#L5642), [stem (r044592)](../dictionary/entries/part-478.txt#L1497) |
| `general, a general, a` | 2 | [concrete (r009198)](../dictionary/entries/part-095.txt#L14966), [concretely (r009200)](../dictionary/entries/part-095.txt#L15758) |
| `has has` | 2 | [self-serving (r041281)](../dictionary/entries/part-440.txt#L6352), [xeriscape (r052426)](../dictionary/entries/part-562.txt#L4543) |
| `have have` | 4 | [New Year resolution (r031097)](../dictionary/entries/part-329.txt#L2532), [resolution (r038833)](../dictionary/entries/part-414.txt#L16971), [tuna (r048528)](../dictionary/entries/part-524.txt#L15354) |
| `held held` | 1 | [contractor (r009632)](../dictionary/entries/part-101.txt#L6350) |
| `his his` | 1 | [average (r002763)](../dictionary/entries/part-027.txt#L10096) |
| `in in` | 4 | [industry (r023286)](../dictionary/entries/part-251.txt#L14696), [oil (r032096)](../dictionary/entries/part-338.txt#L19302), [pal (r033223)](../dictionary/entries/part-351.txt#L23349) |
| `is is` | 19 | [action (r000431)](../dictionary/entries/part-005.txt#L3363), [body (r004805)](../dictionary/entries/part-047.txt#L18242), [carcass (r006615)](../dictionary/entries/part-066.txt#L5518), [certain (r007183)](../dictionary/entries/part-072.txt#L7852), [corpse (r009948)](../dictionary/entries/part-105.txt#L8593), [definite (r011635)](../dictionary/entries/part-124.txt#L8995), [inevitable (r023329)](../dictionary/entries/part-251.txt#L18464), [legal (r026095)](../dictionary/entries/part-278.txt#L16945), [new (r030999)](../dictionary/entries/part-328.txt#L10177), [newness (r031046)](../dictionary/entries/part-328.txt#L15376), [phenomenon (r034511)](../dictionary/entries/part-365.txt#L4920), [plan (r035047)](../dictionary/entries/part-370.txt#L15308), [proceeding (r036527)](../dictionary/entries/part-387.txt#L1790), [remains (r038543)](../dictionary/entries/part-411.txt#L2890), [script (r040827)](../dictionary/entries/part-436.txt#L827) |
| `it it` | 8 | [any (r001784)](../dictionary/entries/part-017.txt#L10069), [curtain (r010862)](../dictionary/entries/part-116.txt#L10520), [description (r012037)](../dictionary/entries/part-128.txt#L10204), [every (r015430)](../dictionary/entries/part-167.txt#L2845), [some (r043395)](../dictionary/entries/part-464.txt#L8731) |
| `like to like to` | 2 | [glimpse (r019112)](../dictionary/entries/part-208.txt#L13827), [withdrawal (r052009)](../dictionary/entries/part-557.txt#L5816) |
| `most most` | 1 | [Madonna (r027495)](../dictionary/entries/part-294.txt#L4078) |
| `no no` | 9 | [decline (r011511)](../dictionary/entries/part-122.txt#L12574), [declining (r011513)](../dictionary/entries/part-122.txt#L13412), [draw (r013556)](../dictionary/entries/part-147.txt#L494), [line (r026540)](../dictionary/entries/part-284.txt#L1888), [refusal (r038362)](../dictionary/entries/part-408.txt#L14226), [refuse (r038363)](../dictionary/entries/part-408.txt#L14994), [say (r040482)](../dictionary/entries/part-432.txt#L5011), [won't (r052104)](../dictionary/entries/part-558.txt#L1814) |
| `not not` | 18 | [bend (r003857)](../dictionary/entries/part-038.txt#L15170), [bow (r005190)](../dictionary/entries/part-051.txt#L6402), [head (r020818)](../dictionary/entries/part-228.txt#L10058), [low (r027148)](../dictionary/entries/part-291.txt#L5784), [lower (r027158)](../dictionary/entries/part-291.txt#L8654), [lowered (r027163)](../dictionary/entries/part-291.txt#L9396), [lowness (r027184)](../dictionary/entries/part-291.txt#L15963), [your (r052594)](../dictionary/entries/part-564.txt#L970) |
| `of of` | 33 | [begin (r003742)](../dictionary/entries/part-037.txt#L11078), [bill (r004166)](../dictionary/entries/part-041.txt#L11588), [carry (r006752)](../dictionary/entries/part-067.txt#L18034), [catalogue (r006902)](../dictionary/entries/part-069.txt#L5445), [chain (r007223)](../dictionary/entries/part-072.txt#L16077), [cost (r010023)](../dictionary/entries/part-106.txt#L5494), [cough (r010075)](../dictionary/entries/part-106.txt#L18350), [course (r010167)](../dictionary/entries/part-108.txt#L278), [foot (r017384)](../dictionary/entries/part-190.txt#L8984), [fork (r017549)](../dictionary/entries/part-192.txt#L11806), [habit (r020227)](../dictionary/entries/part-221.txt#L1235), [holiday (r021595)](../dictionary/entries/part-236.txt#L9035), [kit (r025307)](../dictionary/entries/part-271.txt#L3991), [loaded (r026776)](../dictionary/entries/part-287.txt#L1991), [meet (r028571)](../dictionary/entries/part-304.txt#L12642), [overload (r032933)](../dictionary/entries/part-349.txt#L2595), [pay (r033803)](../dictionary/entries/part-358.txt#L17627), [repair (r038654)](../dictionary/entries/part-412.txt#L10293), [Robinson, Gene (r039429)](../dictionary/entries/part-422.txt#L17845), [sequence (r041445)](../dictionary/entries/part-442.txt#L9994), [series (r041481)](../dictionary/entries/part-442.txt#L15592), [start (r044415)](../dictionary/entries/part-475.txt#L14219), [stream (r044982)](../dictionary/entries/part-482.txt#L5920), [string (r045044)](../dictionary/entries/part-483.txt#L5845), [stump (r045163)](../dictionary/entries/part-484.txt#L18157), [succession (r045356)](../dictionary/entries/part-487.txt#L3503), [take (r046198)](../dictionary/entries/part-497.txt#L1860), [turn (r048587)](../dictionary/entries/part-525.txt#L6333), [weight (r051315)](../dictionary/entries/part-550.txt#L1265) |
| `on on` | 8 | [basketball (r003433)](../dictionary/entries/part-034.txt#L3778), [high (r021308)](../dictionary/entries/part-233.txt#L7058), [position (r035715)](../dictionary/entries/part-378.txt#L1698), [rank (r037780)](../dictionary/entries/part-401.txt#L17227), [rebound (r038029)](../dictionary/entries/part-405.txt#L2768), [top (r047673)](../dictionary/entries/part-514.txt#L13865) |
| `only only` | 2 | [capable (r006498)](../dictionary/entries/part-065.txt#L1667), [capably (r006499)](../dictionary/entries/part-065.txt#L2029) |
| `or or` | 15 | [danger (r011139)](../dictionary/entries/part-119.txt#L6045), [dangerous (r011141)](../dictionary/entries/part-119.txt#L6914), [ground (r019926)](../dictionary/entries/part-218.txt#L1132), [high-risk (r021381)](../dictionary/entries/part-234.txt#L4702), [lay (r025931)](../dictionary/entries/part-276.txt#L11015), [lie (r026362)](../dictionary/entries/part-281.txt#L12297), [open (r032365)](../dictionary/entries/part-342.txt#L550), [origin (r032592)](../dictionary/entries/part-345.txt#L5377), [risk (r039338)](../dictionary/entries/part-421.txt#L15571), [run (r039910)](../dictionary/entries/part-427.txt#L3137), [territory (r046801)](../dictionary/entries/part-504.txt#L4040) |
| `pounds pounds` | 3 | [raid (r037675)](../dictionary/entries/part-400.txt#L14274), [rare (r037818)](../dictionary/entries/part-402.txt#L5225), [species (r043761)](../dictionary/entries/part-468.txt#L7936) |
| `punched punched` | 1 | [stick (r044659)](../dictionary/entries/part-478.txt#L17553) |
| `raises raises` | 14 | [boost (r005023)](../dictionary/entries/part-049.txt#L15455), [double (r013333)](../dictionary/entries/part-144.txt#L11130), [increase (r023084)](../dictionary/entries/part-249.txt#L10329), [increased (r023085)](../dictionary/entries/part-249.txt#L11821), [increasing (r023086)](../dictionary/entries/part-249.txt#L13309), [jack (r024419)](../dictionary/entries/part-263.txt#L19479), [maximization (r028347)](../dictionary/entries/part-302.txt#L9013), [maximize (r028348)](../dictionary/entries/part-302.txt#L9347), [push (r037220)](../dictionary/entries/part-395.txt#L16617), [put (r037245)](../dictionary/entries/part-396.txt#L1866), [quadruple (r037337)](../dictionary/entries/part-396.txt#L20635), [raise (r037709)](../dictionary/entries/part-401.txt#L358), [triple (r048309)](../dictionary/entries/part-522.txt#L6046) |
| `said said` | 2 | [cut (r010903)](../dictionary/entries/part-117.txt#L1593), [half (r020322)](../dictionary/entries/part-222.txt#L5845) |
| `schools were schools were` | 2 | [private (r036453)](../dictionary/entries/part-386.txt#L754), [raid (r037675)](../dictionary/entries/part-400.txt#L14210) |
| `see see` | 7 | [from (r018033)](../dictionary/entries/part-197.txt#L3819), [perspective (r034346)](../dictionary/entries/part-364.txt#L3005), [see (r041105)](../dictionary/entries/part-439.txt#L3690), [view (r050429)](../dictionary/entries/part-540.txt#L12129) |
| `start start` | 1 | [back (r002899)](../dictionary/entries/part-028.txt#L18752) |
| `stringent stringent` | 1 | [exacting (r015468)](../dictionary/entries/part-167.txt#L12205) |
| `take take` | 2 | [cut (r010903)](../dictionary/entries/part-117.txt#L1632), [job (r024676)](../dictionary/entries/part-265.txt#L14293) |
| `that that` | 18 | [break (r005374)](../dictionary/entries/part-053.txt#L1299), [clothes (r008324)](../dictionary/entries/part-084.txt#L12289), [come (r008828)](../dictionary/entries/part-089.txt#L11455), [eater (r014147)](../dictionary/entries/part-154.txt#L130), [galling (r018397)](../dictionary/entries/part-200.txt#L20748), [gear (r018661)](../dictionary/entries/part-203.txt#L14955), [give (r019024)](../dictionary/entries/part-207.txt#L13637), [grow (r019971)](../dictionary/entries/part-218.txt#L15329), [habit (r020227)](../dictionary/entries/part-221.txt#L1244), [installation (r023729)](../dictionary/entries/part-256.txt#L7267), [kick (r025170)](../dictionary/entries/part-270.txt#L4529), [kit (r025307)](../dictionary/entries/part-271.txt#L2723), [meat (r028483)](../dictionary/entries/part-303.txt#L13365), [quit (r037506)](../dictionary/entries/part-398.txt#L18064), [stop (r044844)](../dictionary/entries/part-480.txt#L14398), [strip (r045054)](../dictionary/entries/part-483.txt#L11923) |
| `the the` | 43 | [attraction (r002586)](../dictionary/entries/part-025.txt#L15296), [blaze (r004475)](../dictionary/entries/part-044.txt#L10640), [chain (r007223)](../dictionary/entries/part-072.txt#L16588), [collar (r008681)](../dictionary/entries/part-088.txt#L1788), [command (r008860)](../dictionary/entries/part-090.txt#L4870), [comparison (r008993)](../dictionary/entries/part-091.txt#L19489), [condominium (r009233)](../dictionary/entries/part-096.txt#L5892), [detail (r012143)](../dictionary/entries/part-129.txt#L14549), [direct (r012518)](../dictionary/entries/part-134.txt#L1464), [federal (r016363)](../dictionary/entries/part-178.txt#L8379), [first class (r016811)](../dictionary/entries/part-184.txt#L9434), [first-class (r016812)](../dictionary/entries/part-184.txt#L9813), [forehead (r017480)](../dictionary/entries/part-192.txt#L775), [government (r019493)](../dictionary/entries/part-213.txt#L10744), [joy (r024809)](../dictionary/entries/part-266.txt#L10867), [line (r026540)](../dictionary/entries/part-284.txt#L3947), [lord (r027022)](../dictionary/entries/part-289.txt#L16236), [maintenance (r027640)](../dictionary/entries/part-295.txt#L14232), [module (r029614)](../dictionary/entries/part-314.txt#L10731), [nationalization (r030677)](../dictionary/entries/part-324.txt#L14914), [nationalize (r030678)](../dictionary/entries/part-324.txt#L15236), [public (r036995)](../dictionary/entries/part-393.txt#L5221), [public house (r037009)](../dictionary/entries/part-393.txt#L8623), [pull-down menu (r037081)](../dictionary/entries/part-394.txt#L2597), [race (r037554)](../dictionary/entries/part-399.txt#L10454), [right (r039232)](../dictionary/entries/part-420.txt#L4997), [riot (r039313)](../dictionary/entries/part-421.txt#L5585), [sensational (r041376)](../dictionary/entries/part-441.txt#L6873), [sensationally (r041380)](../dictionary/entries/part-441.txt#L6990), [state (r044438)](../dictionary/entries/part-476.txt#L2700), [tax (r046428)](../dictionary/entries/part-499.txt#L22189), [type (r048767)](../dictionary/entries/part-526.txt#L15768), [visual (r050557)](../dictionary/entries/part-542.txt#L3087), [worker (r052184)](../dictionary/entries/part-559.txt#L6418), [worldwide (r052251)](../dictionary/entries/part-559.txt#L17373) |
| `their their` | 4 | [leave (r026025)](../dictionary/entries/part-278.txt#L3199), [mark (r028010)](../dictionary/entries/part-299.txt#L14905), [sallow (r040189)](../dictionary/entries/part-429.txt#L18531), [sallowness (r040190)](../dictionary/entries/part-429.txt#L19069) |
| `to help to help` | 2 | [rehabilitate (r038433)](../dictionary/entries/part-409.txt#L10831), [rehabilitation (r038434)](../dictionary/entries/part-409.txt#L11183) |
| `to to` | 66 | [assure (r002426)](../dictionary/entries/part-024.txt#L4382), [begin (r003742)](../dictionary/entries/part-037.txt#L11012), [better (r003990)](../dictionary/entries/part-040.txt#L2024), [breath (r005400)](../dictionary/entries/part-053.txt#L11732), [breed (r005422)](../dictionary/entries/part-053.txt#L16192), [bug (r005799)](../dictionary/entries/part-057.txt#L14446), [build (r005811)](../dictionary/entries/part-057.txt#L16903), [church (r007885)](../dictionary/entries/part-079.txt#L11454), [commit (r008907)](../dictionary/entries/part-090.txt#L15295), [cracking (r010285)](../dictionary/entries/part-109.txt#L14640), [down (r013428)](../dictionary/entries/part-145.txt#L4074), [duty (r013963)](../dictionary/entries/part-152.txt#L139), [embark (r014598)](../dictionary/entries/part-158.txt#L10189), [embarkation (r014599)](../dictionary/entries/part-158.txt#L10843), [expectant (r015655)](../dictionary/entries/part-170.txt#L8015), [expectantly (r015656)](../dictionary/entries/part-170.txt#L8132), [forward (r017637)](../dictionary/entries/part-193.txt#L13584), [get (r018888)](../dictionary/entries/part-206.txt#L2338), [guarantee (r020020)](../dictionary/entries/part-219.txt#L4442), [hold (r021584)](../dictionary/entries/part-236.txt#L1336), [howler (r022054)](../dictionary/entries/part-240.txt#L9333), [impatient (r022722)](../dictionary/entries/part-246.txt#L2106), [impatiently (r022723)](../dictionary/entries/part-246.txt#L2228), [job (r024676)](../dictionary/entries/part-265.txt#L12613), [launch (r025872)](../dictionary/entries/part-276.txt#L1735), [look (r026987)](../dictionary/entries/part-289.txt#L4158), [most (r029989)](../dictionary/entries/part-317.txt#L17786), [orchid (r032523)](../dictionary/entries/part-344.txt#L8561), [ought to (r032699)](../dictionary/entries/part-345.txt#L22213), [patient (r033739)](../dictionary/entries/part-357.txt#L25247), [patiently (r033740)](../dictionary/entries/part-357.txt#L25377), [pledge (r035186)](../dictionary/entries/part-372.txt#L10726), [prevent (r036295)](../dictionary/entries/part-384.txt#L3472), [preventable (r036296)](../dictionary/entries/part-384.txt#L3799), [proceed (r036526)](../dictionary/entries/part-387.txt#L600), [promise (r036681)](../dictionary/entries/part-389.txt#L7190), [promotion (r036691)](../dictionary/entries/part-389.txt#L10339), [pursue (r037211)](../dictionary/entries/part-395.txt#L13048), [ride (r039204)](../dictionary/entries/part-419.txt#L11296), [set (r041525)](../dictionary/entries/part-443.txt#L12459), [settle (r041534)](../dictionary/entries/part-444.txt#L246), [should (r042045)](../dictionary/entries/part-449.txt#L16803), [start (r044415)](../dictionary/entries/part-475.txt#L14105), [store (r044861)](../dictionary/entries/part-480.txt#L21483), [swear (r045856)](../dictionary/entries/part-492.txt#L14831), [swearing (r045857)](../dictionary/entries/part-492.txt#L15932), [UN (r048898)](../dictionary/entries/part-527.txt#L14736), [vow (r050699)](../dictionary/entries/part-543.txt#L15511), [wait (r050784)](../dictionary/entries/part-544.txt#L7803), [word (r052155)](../dictionary/entries/part-558.txt#L15163) |
| `towards towards` | 1 | [wheel (r051542)](../dictionary/entries/part-552.txt#L3036) |
| `us us` | 8 | [affection (r000712)](../dictionary/entries/part-008.txt#L4683), [crush (r010686)](../dictionary/entries/part-114.txt#L13162), [devotion (r012236)](../dictionary/entries/part-130.txt#L14388), [infatuation (r023367)](../dictionary/entries/part-252.txt#L3319), [love (r027121)](../dictionary/entries/part-290.txt#L16234), [passion (r033649)](../dictionary/entries/part-356.txt#L11561), [romance (r039542)](../dictionary/entries/part-423.txt#L17601) |
| `was was` | 3 | [accident (r000296)](../dictionary/entries/part-003.txt#L6780), [Jeep (r024557)](../dictionary/entries/part-264.txt#L20499), [tragic (r047966)](../dictionary/entries/part-518.txt#L10965) |
| `wearing wearing` | 2 | [jersey (r024598)](../dictionary/entries/part-265.txt#L2304), [night (r031176)](../dictionary/entries/part-329.txt#L12851) |
| `went went` | 3 | [holiday (r021595)](../dictionary/entries/part-236.txt#L8934), [pay (r033803)](../dictionary/entries/part-358.txt#L18610), [regain (r038369)](../dictionary/entries/part-408.txt#L15957) |
| `what what` | 16 | [blunt (r004716)](../dictionary/entries/part-046.txt#L21957), [bluntness (r004719)](../dictionary/entries/part-046.txt#L22235), [candid (r006415)](../dictionary/entries/part-064.txt#L4393), [candidly (r006420)](../dictionary/entries/part-064.txt#L5878), [direct (r012518)](../dictionary/entries/part-134.txt#L91), [forthright (r017607)](../dictionary/entries/part-193.txt#L7368), [frank (r017763)](../dictionary/entries/part-194.txt#L17681), [frankness (r017773)](../dictionary/entries/part-194.txt#L18809), [honest (r021750)](../dictionary/entries/part-237.txt#L14512), [open (r032365)](../dictionary/entries/part-342.txt#L97), [outspoken (r032816)](../dictionary/entries/part-347.txt#L18873), [outspokenly (r032817)](../dictionary/entries/part-347.txt#L18993), [outspokenness (r032818)](../dictionary/entries/part-347.txt#L19113), [straight (r044909)](../dictionary/entries/part-481.txt#L8343), [upfront (r049788)](../dictionary/entries/part-534.txt#L1518) |
| `when you when you` | 4 | [ask (r002323)](../dictionary/entries/part-023.txt#L677), [direction (r012525)](../dictionary/entries/part-134.txt#L3475), [way (r051178)](../dictionary/entries/part-548.txt#L4577), [which (r051583)](../dictionary/entries/part-552.txt#L15311) |
| `which which` | 3 | [alter (r001246)](../dictionary/entries/part-012.txt#L19134), [fundamentally (r018218)](../dictionary/entries/part-199.txt#L7440), [operate (r032415)](../dictionary/entries/part-342.txt#L17962) |
| `with with` | 2 | [sell (r041294)](../dictionary/entries/part-440.txt#L8237), [unspecified (r049664)](../dictionary/entries/part-532.txt#L11718) |
| `would would` | 4 | [carry (r006752)](../dictionary/entries/part-067.txt#L20391), [sound (r043518)](../dictionary/entries/part-465.txt#L13300) |

## Substitute, do not merely delete

These corrections follow the complete sentence and its grammar or idiom. They still require focused verification when implemented.

| Current text -> proposed text | Occurrences | Affected records |
| --- | ---: | --- |
| `an an advertising campaign -> and an advertising campaign` | 2 | [intensive (r023840)](../dictionary/entries/part-257.txt#L14196), [intensively (r023842)](../dictionary/entries/part-257.txt#L14755) |
| `involved in in collision -> involved in a collision` | 3 | [articulated (r002236)](../dictionary/entries/part-022.txt#L648), [collision (r008723)](../dictionary/entries/part-088.txt#L9811), [lorry (r027053)](../dictionary/entries/part-289.txt#L17252) |
| `Is is worth -> Is it worth` | 2 | [propose (r036769)](../dictionary/entries/part-390.txt#L11065), [resolution (r038833)](../dictionary/entries/part-414.txt#L17009) |
| `heart just wasn't it it -> heart just wasn't in it` | 4 | [heart (r020920)](../dictionary/entries/part-229.txt#L16297), [it (r024362)](../dictionary/entries/part-263.txt#L5687), [t (r046090)](../dictionary/entries/part-495.txt#L13953) |
| `is on on increase -> is on the increase` | 1 | [multi-storey (r030314)](../dictionary/entries/part-321.txt#L4979) |
| `At the same same -> At the same time` | 3 | [propaganda (r036723)](../dictionary/entries/part-389.txt#L21056), [propagandist (r036724)](../dictionary/entries/part-390.txt#L278), [propagandize (r036725)](../dictionary/entries/part-390.txt#L599) |

## Further clear findings outside the historical list

| Current text -> proposed text | Occurrences | Affected records |
| --- | ---: | --- |
| `a small area of land of land -> a small area of land` | 14 | [agricultural (r000870)](../dictionary/entries/part-009.txt#L15958), [agriculturalist (r000871)](../dictionary/entries/part-009.txt#L16148), [agriculture (r000872)](../dictionary/entries/part-009.txt#L16338), [allotment (r001168)](../dictionary/entries/part-012.txt#L5040), [farm (r016162)](../dictionary/entries/part-176.txt#L10115), [homestead (r021707)](../dictionary/entries/part-237.txt#L6579), [market garden (r028026)](../dictionary/entries/part-299.txt#L19948), [market gardener (r028027)](../dictionary/entries/part-299.txt#L20105), [orchard (r032517)](../dictionary/entries/part-344.txt#L4953), [plantation (r035074)](../dictionary/entries/part-371.txt#L2783), [ranch (r037756)](../dictionary/entries/part-401.txt#L10603), [smallholding (r042886)](../dictionary/entries/part-459.txt#L3663), [spread (r044081)](../dictionary/entries/part-472.txt#L820) |
| `used used by planes -> used by planes` | 3 | [aviation (r002769)](../dictionary/entries/part-027.txt#L11381), [fuel (r018127)](../dictionary/entries/part-198.txt#L3903) |

## Hold for source evidence

These are not included in the 475 recommendations. Some are likely errors, but deletion alone is unsafe or the intended wording is not established.

| Candidate | Reason to defer | Source |
| --- | --- | --- |
| `to to` | `to to inch from stem end` appears to have lost a measurement. Do not guess the number. | [drain (r013520)](../dictionary/entries/part-146.txt#L13017) |
| `to to` | `for somebody to to the rescue` lacks a verb. `to come to the rescue` is plausible, but needs source evidence. | [private parts (r036469)](../dictionary/entries/part-386.txt#L5848) |
| `to to` | `Add these to to pigeon` may need `to the pigeon`, not just deletion. | [stock (r044756)](../dictionary/entries/part-479.txt#L18701) |
| `in in` | `Go to Lutece in in expert drag` may involve `in an expert drag`; establish the source wording first. | [do (r013075)](../dictionary/entries/part-141.txt#L3948) |
| `ninety ninety` | The date and surrounding sentence are malformed; do not turn a possible spoken restart into an invented date. | [lock (r026831)](../dictionary/entries/part-287.txt#L14876) |
| `or she was in the or she was in the` | The whole sentence is corrupted, including `She got it her`; a local deletion does not recover it. | [bathtub (r003476)](../dictionary/entries/part-034.txt#L19139) |
| `this is this is` | May be a spoken restart in `It was like this is this is the look of puzzlement`. | [like (r026462)](../dictionary/entries/part-283.txt#L5288) |
| `embrace it embrace it` | Could require punctuation before the repeated imperative rather than deletion. | [right (r039232)](../dictionary/entries/part-420.txt#L3359) |
| `he was he was` | Could be a restart or a lost sentence boundary; compare the source. | [motorist (r030058)](../dictionary/entries/part-318.txt#L10873) |
| `of polling because of polling because` | Likely repeated phrase, but the sentence also lacks an article in `it is direct descendant`; verify the original quote. | [descendant (r012034)](../dictionary/entries/part-128.txt#L9013) |
| `not not` | A double negative or transcription error would change the meaning; verify the original quote. | [rule (r039878)](../dictionary/entries/part-426.txt#L16050) |
| `sugar sugar` | The band-name context suggests a duplicate, but source punctuation or a restart is not established. | [soppy (r043466)](../dictionary/entries/part-465.txt#L868) |
| `visions visions` | Could be elaboration after a missing comma or dash, not necessarily an unwanted repeated noun. | [beautiful (r003623)](../dictionary/entries/part-036.txt#L6684) |
| `i i` | `I I June` looks like an OCR date error, not a repeated pronoun; verify the intended date. | [signet (r042266)](../dictionary/entries/part-452.txt#L10836) |

## Keep valid repetitions

- Grammar: past perfect `had had`; conjunction plus demonstrative `that that person`; indirect object plus possessive `gave her her`; `All it is is`; `all there was was`; `one one micron deep` (one crack, one micron deep).
- Phrasal verb plus another phrase: `coming in in the fog`, `waited for for a long time`, `talking to to agree`, `going on on the school field`, and `the unit they are with with a shield`.
- Parallel possessives: `his and his colleagues' morale`. Do not delete `and his`.
- Emphasis, speech, songs and names: `very very`, `really really`, `wickedly wickedly`, `upper upper echelons`, `Hip, hip`, `Sing Sing`, `Baden Baden`, `Dee Dee`, and `A. A. Milne`.
- Alternative constructions: `would do anything/would give anything/would give your right arm`, `off/far off/far away`, and `not be in shape/be out of shape/be out of condition`.
- Example-text heading boundaries: `Antibodies Antibodies`, `Christmas Christmas`, `Information Information`, and similar title-plus-sentence combinations. These may warrant punctuation/layout review, but deleting one word would destroy the original heading or sentence.
- Lists: `Extra Large, Large`, `seat belt, belt`, and `men's singles, women's singles, women's doubles` describe different categories.

## Historical strings not found

A literal, case-insensitive source search found no current occurrence of these 19 historical word strings. Absence does not prove how or when they changed:

`a strip a strip`, `almighty almighty`, `brass brass`, `far far`, `fifty fifty`, `flat flat`, `girl girl`, `good good`, `good offices good offices`, `hot hot`, `ideas ideas`, `into into`, `mysterious mysterious`, `quiet quiet`, `right right`, `sb sb`, `somebody somebody`, `the red carpet the red carpet`, `your your`.

Other unmatched regex groups were shifted matches of valid repeated expressions, symbolic/number sequences, or substring artifacts such as `up up` inside `group up` or `up upon`. They are not blanket deletion targets.

## Per-context review appendix

The following inventory lists the selected deletion contexts and their occurrence counts. Full source lines and record locations from the audit are also retained locally in build/forum93-reviewed-fixes.json. No automatic replacement rules were added.

| Type | Source context | Count | Example location |
| --- | --- | ---: | --- |
| `a a` | as a a first-rate draftsman. | 1 | [reputation (r038759)](../dictionary/entries/part-413.txt#L15620) |
| `a a` | get and still be called a a pond? | 1 | [pond (r035554)](../dictionary/entries/part-376.txt#L5405) |
| `a a` | A A body perm is one that creates volume and body rather than | 1 | [curl (r010831)](../dictionary/entries/part-116.txt#L3312) |
| `a a` | A A separate Measure makes financial provision for them, which | 1 | [depend (r011930)](../dictionary/entries/part-127.txt#L10136) |
| `a a` | Anyway, it would be a a | 2 | [proposition (r036772)](../dictionary/entries/part-390.txt#L12141) |
| `a a` | He gave her a a long, slow, lingering kiss. | 8 | [kiss (r025299)](../dictionary/entries/part-271.txt#L2354) |
| `a a` | Jaguar had a a hectic session, with one | 1 | [maker (r027666)](../dictionary/entries/part-296.txt#L8745) |
| `a a` | Thers's a a | 1 | [slight (r042755)](../dictionary/entries/part-457.txt#L14121) |
| `about about` | My colleagues kept making comments about about my lack of experience. | 4 | [experience (r015675)](../dictionary/entries/part-170.txt#L12962) |
| `about about` | be particular about about | 11 | [choose (r007775)](../dictionary/entries/part-078.txt#L12532) |
| `about editorial about editorial` | For enquiries about editorial about editorial subjects please see page 4- do not | 1 | [coupon (r010161)](../dictionary/entries/part-107.txt#L18137) |
| `after after` | free from court after after it was revealed that a detective in the case was sleeping with his first wife. | 5 | [free (r017811)](../dictionary/entries/part-195.txt#L2547) |
| `an an` | There is an an | 1 | [unparalleled (r049519)](../dictionary/entries/part-532.txt#L1359) |
| `and and` | better for Steve White, who took aim and and hit the target with some style. | 1 | [bounce (r005154)](../dictionary/entries/part-050.txt#L20921) |
| `and and` | . In the 1940s and 1950s he played in various bands including Duke Ellington's band. In the early 1950s he played with Charlie Parker and and started his own record company called Debut Records. He recorded many records, especially during the 1960s. He was known for sometimes being very | 1 | [Mingus, Charles (r029231)](../dictionary/entries/part-310.txt#L20411) |
| `and and` | The ball couldn't have bounced better for Steve White, who took aim and and | 1 | [target (r046342)](../dictionary/entries/part-499.txt#L834) |
| `and and` | The vice president grabbed Cyrus's long microphone cord and and began | 1 | [whip (r051600)](../dictionary/entries/part-552.txt#L18152) |
| `and and` | The vice president grabbed Cyrus's long microphone cord and and began whipping it around like a | 1 | [lariat (r025766)](../dictionary/entries/part-274.txt#L17265) |
| `and and` | happens over a period of time and and involves strong feelings | 4 | [debate (r011406)](../dictionary/entries/part-121.txt#L10984) |
| `apparent apparent` | Despite the apparent apparent emphasis on | 1 | [high (r021308)](../dictionary/entries/part-233.txt#L8186) |
| `are are` | We are are | 1 | [big (r004083)](../dictionary/entries/part-040.txt#L16455) |
| `are are` | We are are so big, and | 2 | [along (r001216)](../dictionary/entries/part-012.txt#L14029) |
| `as as` | for learning and knowledge sharing as as well as information technologies. | 1 | [opportunity (r032452)](../dictionary/entries/part-343.txt#L8777) |
| `at at` | are offered a position at at least the same level as their last job. | 1 | [employee (r014711)](../dictionary/entries/part-159.txt#L9809) |
| `at at` | It is at at least a little hidden in the fabric of movies and | 1 | [newscast (r031057)](../dictionary/entries/part-328.txt#L18099) |
| `be be` | Bricks and mortar were once thought to be be as good as money in the bank. | 3 | [solid (r043352)](../dictionary/entries/part-463.txt#L17737) |
| `be be` | This covers 90 per cent of their respective exports and will be be | 2 | [phase (r034503)](../dictionary/entries/part-365.txt#L3573) |
| `been been` | had been been broken. | 1 | [stalemate (r044295)](../dictionary/entries/part-474.txt#L4433) |
| `been been` | Since then, 1, 434 other people have been been killed in the | 2 | [city (r008008)](../dictionary/entries/part-080.txt#L11297) |
| `been been` | The president himself ordered studies of the feasibility of tougher policies than had been been pursued under Truman against the | 2 | [bloc (r004559)](../dictionary/entries/part-045.txt#L10230) |
| `before reaching before reaching` | , I decided to make a phone call before reaching before reaching for my cheque book. | 1 | [chap (r007313)](../dictionary/entries/part-074.txt#L3626) |
| `but but` | Most of us value human life, but but some people think of animals as being equally important. | 6 | [although (r001258)](../dictionary/entries/part-013.txt#L956) |
| `can can` | supporting a particular person, party, set of beliefs, etc - used especially about someone you can can trust and depend on to support you | 16 | [devoted (r012233)](../dictionary/entries/part-130.txt#L13604) |
| `details details` | For course details details and | 10 | [advance (r000621)](../dictionary/entries/part-007.txt#L6269) |
| `for for` | for for a disease or a technological breakthrough. | 1 | [cure (r010823)](../dictionary/entries/part-116.txt#L559) |
| `for for` | to go to someone and ask them for for their advice, especially a professional person such as a lawyer or doctor. | 2 | [consult (r009519)](../dictionary/entries/part-099.txt#L14401) |
| `for for` | were highlighted by researchers for for the Halifax Building Society who quizzed 4,000 youngsters aged 12 to 16. | 2 | [cut (r010903)](../dictionary/entries/part-117.txt#L3941) |
| `for for` | If I was a scientist it would be like finding a cure for for a disease or a | 3 | [breakthrough (r005390)](../dictionary/entries/part-053.txt#L9782) |
| `for for` | asking for for ordinary people's views | 4 | [consultation (r009522)](../dictionary/entries/part-099.txt#L15804) |
| `for literature for literature` | , and Communist leader from Chile who won the Nobel Prize for Literature for Literature in 1971 | 1 | [Neruda, Pablo (r030921)](../dictionary/entries/part-327.txt#L4953) |
| `from from` | from from a few old favorites. | 1 | [preview (r036306)](../dictionary/entries/part-384.txt#L5087) |
| `from from` | stem from from (doing) something | 8 | [arise (r002106)](../dictionary/entries/part-020.txt#L13263) |
| `general, a general, a` | Mastic asphalt can be laid over any deck but, in general, a general, a | 2 | [concrete (r009198)](../dictionary/entries/part-095.txt#L14966) |
| `has has` | a garden or area that has has been specially designed so that it needs very little water | 1 | [xeriscape (r052426)](../dictionary/entries/part-562.txt#L4543) |
| `has has` | Since Schoenberg's day, modernism has has not been averse to | 1 | [self-serving (r041281)](../dictionary/entries/part-440.txt#L6352) |
| `have have` | Year legislation, many drivers have have been making a New Year | 1 | [resolution (r038833)](../dictionary/entries/part-414.txt#L16925) |
| `have have` | legislation, many drivers have have been making a New Year | 1 | [resolution (r038833)](../dictionary/entries/part-414.txt#L16971) |
| `have have` | These importers have have agreed to finance and police an inspectorate to ensure that they are not unwittingly buying drift-net | 1 | [tuna (r048528)](../dictionary/entries/part-524.txt#L15354) |
| `have have` | With the New Year legislation, many drivers have have been making a | 1 | [New Year resolution (r031097)](../dictionary/entries/part-329.txt#L2532) |
| `held held` | Formal meetings are held held bi-monthly when all the | 1 | [contractor (r009632)](../dictionary/entries/part-101.txt#L6350) |
| `his his` | Health bosses say his his night payments are five times | 1 | [average (r002763)](../dictionary/entries/part-027.txt#L10096) |
| `in in` | are the women who shared her bachelor-girl pad in in Knightsbridge before she was married. | 1 | [pal (r033223)](../dictionary/entries/part-351.txt#L23349) |
| `in in` | He works in in the oil industry. | 3 | [industry (r023286)](../dictionary/entries/part-251.txt#L14696) |
| `is is` | is is used when you are thinking about the body as an object rather than a person | 5 | [body (r004805)](../dictionary/entries/part-047.txt#L17076) |
| `is is` | He is is now | 1 | [plan (r035047)](../dictionary/entries/part-370.txt#L15308) |
| `is is` | He is is now planning | 4 | [action (r000431)](../dictionary/entries/part-005.txt#L2977) |
| `is is` | He is is virtually assured of becoming the next prime minister. | 4 | [certain (r007183)](../dictionary/entries/part-072.txt#L7160) |
| `is is` | He lives in South Stoke in Oxfordshire and is is working flat out on a | 1 | [script (r040827)](../dictionary/entries/part-436.txt#L827) |
| `is is` | The idea that we may be able to live forever is is not a new phenomenon. | 4 | [new (r030999)](../dictionary/entries/part-328.txt#L10177) |
| `it it` | , even if it it is a blank black curtain. | 7 | [any (r001784)](../dictionary/entries/part-017.txt#L9569) |
| `it it` | The action must take place against a backdrop of some description, even if it it is a blank | 1 | [curtain (r010862)](../dictionary/entries/part-116.txt#L10520) |
| `like to like to` | of how he would like to like to see himself. | 1 | [glimpse (r019112)](../dictionary/entries/part-208.txt#L13827) |
| `like to like to` | , he offered a glimpse of how he would like to like to see himself. | 1 | [withdrawal (r052009)](../dictionary/entries/part-557.txt#L5816) |
| `most most` | ) a US singer and film actress, one of the most most successful | 1 | [Madonna (r027495)](../dictionary/entries/part-294.txt#L4078) |
| `no no` | say no no | 9 | [decline (r011511)](../dictionary/entries/part-122.txt#L12574) |
| `not not` | He bowed his head and tried not not to look at her. | 18 | [bend (r003857)](../dictionary/entries/part-038.txt#L14653) |
| `of of` | if someone or something falls or moves unsteadily under the weight of of something, they do this because they are carrying something that is too heavy for them to support | 4 | [carry (r006752)](../dictionary/entries/part-067.txt#L18034) |
| `of of` | in the Anglican Church when he was chosen to be the Bishop of of New Hampshire in 2003. The decision to give Robinson this job caused a lot of disagreement among Anglicans about whether it was right to allow a gay man to become a bishop. Some bishops were worried that it might cause a split in the Anglican Church. | 1 | [Robinson, Gene (r039429)](../dictionary/entries/part-422.txt#L17845) |
| `of of` | They have me the number of of Lomond Books to ring, when he | 1 | [holiday (r021595)](../dictionary/entries/part-236.txt#L9035) |
| `of of` | a set of of tools or equipment that you use to repair something | 4 | [kit (r025307)](../dictionary/entries/part-271.txt#L3867) |
| `of of` | get into the habit of of doing something | 6 | [begin (r003742)](../dictionary/entries/part-037.txt#L11078) |
| `of of` | meet the cost of of doing something | 9 | [bill (r004166)](../dictionary/entries/part-041.txt#L11588) |
| `of of` | stream of of | 8 | [catalogue (r006902)](../dictionary/entries/part-069.txt#L5445) |
| `on on` | is not based on on how many points, rebounds or assists I get. | 1 | [basketball (r003433)](../dictionary/entries/part-034.txt#L3778) |
| `on on` | My best basketball is not based on on how many points, | 1 | [rebound (r038029)](../dictionary/entries/part-405.txt#L2768) |
| `on on` | be high in/on on | 6 | [high (r021308)](../dictionary/entries/part-233.txt#L7058) |
| `only only` | Blackburn now look to be the only only team | 2 | [capable (r006498)](../dictionary/entries/part-065.txt#L1667) |
| `or or` | to talk about a particular subject when there is a risk that you may offend, annoy, or or upset someone | 10 | [danger (r011139)](../dictionary/entries/part-119.txt#L6045) |
| `or or` | something comes from a particular place or or develops from a particular situation | 5 | [lie (r026362)](../dictionary/entries/part-281.txt#L10703) |
| `pounds pounds` | worth half a million pounds pounds have been stolen in raids around the country. | 2 | [rare (r037818)](../dictionary/entries/part-402.txt#L5225) |
| `pounds pounds` | Last year rare species worth half a million pounds pounds have been | 1 | [raid (r037675)](../dictionary/entries/part-400.txt#L14274) |
| `punched punched` | The young suspects then allegedly kicked and punched punched the infant and, allegedly, possibly | 1 | [stick (r044659)](../dictionary/entries/part-478.txt#L17553) |
| `raises raises` | if someone raises raises a tax, price, temperature etc, they increase it | 14 | [boost (r005023)](../dictionary/entries/part-049.txt#L15455) |
| `said said` | It said said contamination levels must be | 2 | [cut (r010903)](../dictionary/entries/part-117.txt#L1593) |
| `schools were schools were` | He remembers when schools were schools were closed for fear of catastrophic | 1 | [raid (r037675)](../dictionary/entries/part-400.txt#L14210) |
| `schools were schools were` | He remembers when schools were schools were closed for fear of catastrophic bombing raids in wartime Edinburgh and classes were spread among | 1 | [private (r036453)](../dictionary/entries/part-386.txt#L754) |
| `see see` | A child can only see see the world from his or her own perspective. | 7 | [from (r018033)](../dictionary/entries/part-197.txt#L3819) |
| `start start` | Companies will start start moving their | 1 | [back (r002899)](../dictionary/entries/part-028.txt#L18752) |
| `stringent stringent` | It is built to meet our own stringent stringent standards and more importantly, to satisfy your own | 1 | [exacting (r015468)](../dictionary/entries/part-167.txt#L12205) |
| `take take` | In part two: Clean round the bend.Sweepers offer to take take a pay | 1 | [cut (r010903)](../dictionary/entries/part-117.txt#L1632) |
| `take take` | In part two: Clean round the bend.Sweepers offer to take take a pay cut to | 1 | [job (r024676)](../dictionary/entries/part-265.txt#L14293) |
| `that that` | a set of clothes that that you wear when you play football, tennis etc | 4 | [clothes (r008324)](../dictionary/entries/part-084.txt#L12289) |
| `that that` | that that animals have suffered and they need not have. | 1 | [galling (r018397)](../dictionary/entries/part-200.txt#L20748) |
| `that that` | to stop doing something that that has been an unhealthy or harmful habit | 9 | [break (r005374)](../dictionary/entries/part-053.txt#L1299) |
| `that that` | One of the cost-cutting measures that that the company is examining is to share the | 1 | [installation (r023729)](../dictionary/entries/part-256.txt#L7267) |
| `that that` | a person or animal that that eats meat | 3 | [eater (r014147)](../dictionary/entries/part-154.txt#L73) |
| `the the` | and pride, as the the veterans of the resistance are reunited in Brussels. | 1 | [joy (r024809)](../dictionary/entries/part-266.txt#L10867) |
| `the the` | for the the Duchess - and by now she was totally out of the Palace's control. | 2 | [attraction (r002586)](../dictionary/entries/part-025.txt#L15246) |
| `the the` | name can be specified so that only the the names of packages | 1 | [module (r029614)](../dictionary/entries/part-314.txt#L10731) |
| `the the` | of the the product. | 1 | [worldwide (r052251)](../dictionary/entries/part-559.txt#L17373) |
| `the the` | on peace time service graves in the the county. | 1 | [maintenance (r027640)](../dictionary/entries/part-295.txt#L14232) |
| `the the` | picture yet of the the world's largest intelligence-gathering organization. | 1 | [detail (r012143)](../dictionary/entries/part-129.txt#L14549) |
| `the the` | was knit in concentration as she listened to the the litigator. | 1 | [forehead (r017480)](../dictionary/entries/part-192.txt#L775) |
| `the the` | , the characters shift to the left, instead of the the right as normal. | 1 | [type (r048767)](../dictionary/entries/part-526.txt#L15768) |
| `the the` | -down menu of directories whose contents are displayed within the open window when the the directory is highlighted. | 1 | [pull-down menu (r037081)](../dictionary/entries/part-394.txt#L2597) |
| `the the` | Almost thirty percent of the the population are employers, managers or | 1 | [worker (r052184)](../dictionary/entries/part-559.txt#L6418) |
| `the the` | Almost thirty percent of the the population are employers, managers or white | 1 | [collar (r008681)](../dictionary/entries/part-088.txt#L1788) |
| `the the` | But the the | 1 | [lord (r027022)](../dictionary/entries/part-289.txt#L16236) |
| `the the` | He re-did the the | 1 | [condominium (r009233)](../dictionary/entries/part-096.txt#L5892) |
| `the the` | He was the leader of the Labour controlled council which came into conflict with the the Government over | 1 | [tax (r046428)](../dictionary/entries/part-499.txt#L22189) |
| `the the` | In 1971, the General Nursing Council convened a committee to look into the the use of | 1 | [visual (r050557)](../dictionary/entries/part-542.txt#L3087) |
| `the the` | Notice that as you type the number, the characters shift to the left, instead of the the | 1 | [right (r039232)](../dictionary/entries/part-420.txt#L4997) |
| `the the` | Notting Hill Carnival began unofficially in 1959 as a response to the the previous year's | 2 | [race (r037554)](../dictionary/entries/part-399.txt#L10454) |
| `the the` | Others are in the the Eagle and Child | 1 | [public house (r037009)](../dictionary/entries/part-393.txt#L8623) |
| `the the` | She is the the | 2 | [sensational (r041376)](../dictionary/entries/part-441.txt#L6873) |
| `the the` | The government has promised increased spending on the the state education system. | 7 | [federal (r016363)](../dictionary/entries/part-178.txt#L8379) |
| `the the` | Two appliances from the the town's fire station raced to the scene to | 1 | [blaze (r004475)](../dictionary/entries/part-044.txt#L10640) |
| `the the` | You can't really make a direct comparison between the the two schools. | 5 | [comparison (r008993)](../dictionary/entries/part-091.txt#L19250) |
| `the the` | Your calls should cost around the the price of a | 2 | [first class (r016811)](../dictionary/entries/part-184.txt#L9434) |
| `the the` | a system of passing decisions from people at the the top to the bottom | 6 | [chain (r007223)](../dictionary/entries/part-072.txt#L16211) |
| `their their` | their their sallow | 2 | [leave (r026025)](../dictionary/entries/part-278.txt#L3199) |
| `their their` | The drip, drip of winter skis propped up outside rooms have left their their | 2 | [sallow (r040189)](../dictionary/entries/part-429.txt#L18531) |
| `to help to help` | This fund was set up to help to help | 2 | [rehabilitate (r038433)](../dictionary/entries/part-409.txt#L10831) |
| `to to` | an international organization that almost every country in the world belongs to. It was started in 1945 to to try to find peaceful solutions to international problems and to make sure that countries work together to find peace. Its | 1 | [UN (r048898)](../dictionary/entries/part-527.txt#L14736) |
| `to to` | bug from an old neighbour who encouraged him to to start breeding the plants. | 1 | [orchid (r032523)](../dictionary/entries/part-344.txt#L8561) |
| `to to` | from an old neighbour who encouraged him to to start breeding the plants. | 1 | [bug (r005799)](../dictionary/entries/part-057.txt#L14446) |
| `to to` | how to to | 1 | [ride (r039204)](../dictionary/entries/part-419.txt#L11296) |
| `to to` | in order to to prevent howlers. | 1 | [store (r044861)](../dictionary/entries/part-480.txt#L21483) |
| `to to` | individuals to to | 1 | [pursue (r037211)](../dictionary/entries/part-395.txt#L13048) |
| `to to` | is using information about the type of data stored in order to to prevent howlers. | 1 | [most (r029989)](../dictionary/entries/part-317.txt#L17786) |
| `to to` | playoffs when Watford lost to to Blackburn Rovers over two legs three seasons ago. | 1 | [promotion (r036691)](../dictionary/entries/part-389.txt#L10339) |
| `to to` | to to | 3 | [prevent (r036295)](../dictionary/entries/part-384.txt#L3472) |
| `to to` | And plans are already afoot to to | 2 | [build (r005811)](../dictionary/entries/part-057.txt#L16903) |
| `to to` | Bill got the orchid bug from an old neighbour who encouraged him to to | 1 | [breed (r005422)](../dictionary/entries/part-053.txt#L16192) |
| `to to` | One of the most important is using information about the type of data stored in order to to prevent | 1 | [howler (r022054)](../dictionary/entries/part-240.txt#L9333) |
| `to to` | commit to to do something | 10 | [assure (r002426)](../dictionary/entries/part-024.txt#L4382) |
| `to to` | get down to to doing something | 12 | [begin (r003742)](../dictionary/entries/part-037.txt#L10987) |
| `to to` | look forward to to doing something | 12 | [breath (r005400)](../dictionary/entries/part-053.txt#L11732) |
| `to to` | ought to to do something | 5 | [better (r003990)](../dictionary/entries/part-040.txt#L2024) |
| `to to` | settle down to to doing something | 12 | [begin (r003742)](../dictionary/entries/part-037.txt#L11012) |
| `towards towards` | and hurtles towards towards them. | 1 | [wheel (r051542)](../dictionary/entries/part-552.txt#L3036) |
| `us us` | My mother never showed us us any affection. | 8 | [affection (r000712)](../dictionary/entries/part-008.txt#L4683) |
| `was was` | Broadus was was | 1 | [Jeep (r024557)](../dictionary/entries/part-264.txt#L20499) |
| `was was` | Coroner David Gibbons said he was satisfied that Mr Pollards death was was a | 2 | [accident (r000296)](../dictionary/entries/part-003.txt#L6780) |
| `wearing wearing` | they were wearing wearing Tuesday night. | 1 | [jersey (r024598)](../dictionary/entries/part-265.txt#L2304) |
| `wearing wearing` | These are the Celtics who have turned the stomachs of their loyalists greener than the jerseys they were wearing wearing | 1 | [night (r031176)](../dictionary/entries/part-329.txt#L12851) |
| `went went` | and if they went went sick they lost their jobs. | 2 | [holiday (r021595)](../dictionary/entries/part-236.txt#L8934) |
| `went went` | With them went went whatever chance I ever had of | 1 | [regain (r038369)](../dictionary/entries/part-408.txt#L15957) |
| `what what` | saying exactly what what you think, without being afraid of what other people will think | 16 | [blunt (r004716)](../dictionary/entries/part-046.txt#L21957) |
| `when you when you` | use this when you when you want to know exact details about which direction something is in, about which direction someone is travelling in etc | 4 | [ask (r002323)](../dictionary/entries/part-023.txt#L677) |
| `which which` | the rules by which which business operates. | 2 | [alter (r001246)](../dictionary/entries/part-012.txt#L19134) |
| `which which` | It is going to fundamentally alter the rules by which which | 1 | [operate (r032415)](../dictionary/entries/part-342.txt#L17962) |
| `with with` | For the consent to be operative it must be such as to clothe the agent with with apparent authority to | 1 | [sell (r041294)](../dictionary/entries/part-440.txt#L8237) |
| `with with` | The robbers, described as Afro Carribean, made off with with an | 1 | [unspecified (r049664)](../dictionary/entries/part-532.txt#L11718) |
| `would would` | I knew the sound of the horn would would carry for miles. | 4 | [carry (r006752)](../dictionary/entries/part-067.txt#L19507) |
