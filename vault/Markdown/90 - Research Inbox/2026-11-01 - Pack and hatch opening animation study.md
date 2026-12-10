# Pack and hatch opening animation study

2026-11-01. Evidence is mixed: code reading of local place files, plus press, wiki and community sources. Label: Community observation. Not yet validated by a playtest of the resulting animation.

## Read directly from code
- Pet Simulator X: the egg floats in front of the camera at tiny scale and the world gets depth of field, so there is no separate stage. Three taps gate the open, each with a wobble of about 0.5s on an exponential ease and rising gamepad rumble (0.3, 0.6, 0.9, 1.0). The egg then swells on Back In over 0.1s and pops. Results scale in on Back Out over 0.3s. Rare results get a long separate build-up.
- Slime RNG: only rare results get the cutscene. The odds counter climbs on 2^(10x-10) over 3.5s, bounces, then lands with a 1.75 scale punch, with confetti later.

## From outside sources
- Hearthstone: cards land face down and the player turns each one, which gives control of pacing. Source: hearthstone.wiki.gg/wiki/Card_pack
- EA FC: fans credit sequential teasing with tension and complain when animations run long or tell the result early. Source: forums.ea.com FC 27 feedback thread, a player opinion.
- Pokemon TCG Pocket: the developers describe recreating the physical feel of a card, and name sound as key. Source: corporate.pokemon.co.jp/en/topics/detail/t-28/
- Hit stop of about 50 to 100ms, with effects scaled to importance so big moments stay big. Sources: wayline.io/learn/game-feel/1 and the Bayreuth GxD 10 slides on Juice It or Lose It.

## Lesson from building it
Adding effects made the animation worse. Daniel rejected a version with rays, tinted backdrop, counter, confetti and sound as worse than a simpler one.
