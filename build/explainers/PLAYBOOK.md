# Daily explainer reel playbook (CalcSouq Instagram, Malayalam)
## RULE (Paulson, 12 Dec 2026) — topic confirmation + top quality
- Never make or post a reel until Paulson has picked the topic. Each day first send him 3 options
  (title ML+EN, cover hook, what viewers learn, why it's trending, cover image idea) and wait for "1/2/3".
- Quality bar is top class: check frames at full size before rendering, readable pacing,
  animated host, realistic click-bait cover, facts checked with 2 sources.

Read first: AGENTS.md, build/CONTENT_STRATEGY.md (esp. "Paulson, 12 Dec 2026"), build/explainers/topics.md, the end of
build/ig-queue.md. Never log in anywhere. Never upload to YouTube (Paulson does that). No real people's likeness,
no brand logos, no copyrighted characters or music. Facts: 2 sources each, saved in the episode's sources.md.

## 0. Budget (ElevenLabs credits)
- mcp ElevenLabs account_get_usage: remaining = character_limit - character_count.
- Narration costs about 0.56 credits per Malayalam character (about 650-750 for a 70 s reel).
- remaining < 1,150 (narration + one realistic cover still): do NOT make a video. Tell Paulson credits are too low (next reset date from the usage call) and stop.
- New music bed (ElevenLabs Music, about 900 credits for 2 min, ~7.5 per second) only if remaining after narration
  is above 8,000. Otherwise no music (Paulson: new music for each video or no music; never reuse a track).

## 1. Topic
- WebSearch (several queries, this week): popular English explainer channels and their newest/most-viewed videos,
  e.g. Kurzgesagt, Veritasium, Real Engineering, Wendover Productions, Vox, The B1M, Practical Engineering,
  Johnny Harris, Mark Rober, Wired "how it works", plus Google/YouTube trending "how does ... work".
- Choose one visual "how does X work / why doesn't X fall / what happens when" topic that Malayalis will care about
  (Kerala, India, Gulf links are a bonus). Add it to topics.md "Trending this week" with the inspiring video + date.
  If nothing fits, take the first backlog item.
- Our explanation must be original: no copied script, no footage, no screenshots, do not name the inspiring channel
  on screen.

## 2. Script (simple Malayalam, host speaks in first person)
- 6-7 scenes, narration 60-80 s total (about 1,000-1,250 Malayalam characters at ~15.7 chars/s).
- Scene 1 = curiosity hook question in the first 2 seconds ("കപ്പൽ മല കയറുമോ?").
- One idea per scene, everyday comparisons, short sentences, no jargon without an instant explanation.
- A surprise fact somewhere in the middle; a "so that's why" line near the end.
- Last scene: d = "end", poses ["shrug", "wave"], "ask" = the comment question, sentences:
  1) the comment question + "കമന്റിൽ പറയൂ."  2) "കൂടുതൽ വീഡിയോകൾക്ക് യൂട്യൂബിൽ കാൽക്സൂക്ക് സബ്സ്ക്രൈബ് ചെയ്യൂ, ഇൻസ്റ്റാഗ്രാമിൽ ഫോളോ ചെയ്യൂ. കൂടുതൽ വിവരങ്ങൾ കാൽക്സൂക്ക് ഡോട്ട് കോമിൽ."
- Write youtube/reels/<YYYY-MM-DD>-<slug>/storyboard.py that writes scenes.json in the kit format
  (see build/explainer_kit.py docstring), including "_cover": {"l1": hook, "l2": second hook line, "sub": subline}.
  Count characters before generating speech.

## 3. Narration (ElevenLabs flow Lvp3ap5rYs0BfCrbXJW2)
- creative_duplicate_flow_nodes from node I0UuLaWWfdBkyOOqImtf (eleven_v3, Malayalam, voice Unkn6jPAqw7ltVslVduh
  "Mahendran J"), one copy per scene, copy_incoming_edges false, labels "<slug> R1".. ; creative_update_flow_nodes with
  each scene's full text as prompt; creative_run_flow_nodes with generations_count 1 (estimate_only first).
- After ~20 s: creative_get_flow_run_status with all session_ids (large output goes to a file). From "media": per
  session, duration_secs -> audio.json, words where type == "word" -> words.json as [[start, end], ...].
  Check the word count equals the whitespace word count of the scene text; if not, fix the text split and redo.
- Save nodes.json + sessions.json in the episode folder.

## 4. Animation (build/reel_<slug>.py using build/explainer_kit.py)
- Template: build/reel_temple_simple.py shows rich diagrams (flows, cross-sections, bars, counters, icons).
- Every scene must MOVE: water rising, trains gliding, arrows growing, gears turning, dots flowing, counters counting,
  things popping in as the host says them (use K.ts(s, k) = start of sentence k). Labels max ~4 words, big (>= 40 px).
- Panel area is 1000x720 (drawn at 2x via D2). Host bottom-left, speech bubble right, both automatic.
- Poses per sentence: explain, point_up, point_left, think, shrug, surprise, count, both_up, wave, point_self, rest.
- COVER = REALISTIC PHOTO STYLE, NEVER A CARTOON (Paulson, 12 Dec 2026). Generate one photo-realistic still of the key
  object/place (ElevenLabs image, model gemini-3.1-flash-lite-image, ~206 credits, estimate first; "Hyper-realistic
  cinematic photo ... no text, no logos, no recognisable real people"). The sandbox can't download it directly: open its
  content_url in the cloud browser and save a screenshot, or reuse a realistic still already in build/reel_assets.
  Never use a company's or a news site's photos (copyright). Then build the cover with
  K.photo_cover(out, still, l1, l2, sub, focus=(x,y), ring=(x,y)) and look at it.
- Check: python3 build/reel_<slug>.py --sheet /tmp/sheet.jpg and look at it (Read). Fix overlaps, cut text, empty
  panels. The cover must make people curious (big question, the surprising object ringed in gold).
- Render: python3 build/reel_<slug>.py R1 R2 ... (two processes in parallel, half the scenes each), then --segments.
  Copy the cover to build/static/media/ig/<YYYY-MM-DD>-<slug>-cover.jpg.

## 5. Publish the files
- From the repo root: python3 build/build.py site; git add the new build files and the new site/media files only;
  git commit; git checkout -- site (drop incidental rebuild diffs); git pull --rebase; git push.
- Wait for Vercel: gh api repos/paulzn1995/calcsouq/commits/<sha>/status --jq .state == success.

## 6. Final video (ElevenLabs composition, 0 credits)
- creative_attach_reference_file (flow above) for https://www.calcsouq.com/media/yt/<slug>/segA.mp4?v=1 and segB
  (404 right after deploy: wait 60 s and retry with ?v=2).
- creative_add_flow_node node_type composition, model eleven_composition, auto_mix true, tracks:
  video [segA, segB]; narration [R1 gap 0, R2 gap g2, ...] with gaps from `python3 build/reel_<slug>.py --gaps`;
  music track (volume 0.15, fade_in 1, fade_out 2) only if a new music bed was made, and then setup(total=<music s>).
  Example node: bBrXRy7PuWKHDLQ8if5c (Temple). Run with generations_count 1, then get_flow_run_status for master_url
  (1080x1920). The master_url is signed and expires in about 3 hours: post right away.

## 7. Post to Instagram (Windsor, connector instagram, account 17841475782919277)
- execute_action create_video_post: video_url = master_url, cover_url = https://www.calcsouq.com/media/ig/<file>,
  share_to_feed true, is_ai_generated true, caption:
  hook line (Malayalam + English) / 4-5 short emoji lines with the key facts / comment question 👇 /
  "▶️ YouTube: youtube.com/@calcsouq" / "🌐 www.calcsouq.com" / "കൂടുതൽ അറിയാൻ YouTube-ൽ CalcSouq സബ്സ്ക്രൈബ് ചെയ്യൂ · Instagram @calcsouq ഫോളോ ചെയ്യൂ" /
  "Follow @calcsouq for more" / a search-phrase line (English + Malayalam phrases people type) /
  20-25 hashtags (topic + broad + #MalayalamReels #KeralaReels #Malayali #Kerala #ExplainedSimply), 30 max.
  Captions can't be edited later through the API, so get it right first time.
- Right after posting, add a create_comment on the new media with MORE search words (English + Malayalam phrases)
  and 20 extra hashtags not used in the caption (Paulson, 12 Dec 2026: tags and search words on every video).
- Log the post in build/ig-queue.md (row + caption block with media id), move the topic to "Done" in topics.md,
  commit and push.

## 8. Report
- One short message to Paulson: topic, why it was picked (the trending video), media id, credits left, and anything
  that went wrong. End with the CalcSouq links:
  https://www.calcsouq.com · https://github.com/paulzn1995/calcsouq · https://search.google.com/search-console ·
  https://adsense.google.com · https://vercel.com/dashboard · https://porkbun.com/account/domainsSpeedy
