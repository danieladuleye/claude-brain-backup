Created At: 2026-12-26T01:37:06-06:00
Completed At: 2026-12-26T01:37:14-06:00
The search for "Roblox Pose.EasingStyle applies between current keyframe and next keyframe OR previous keyframe documentation devforum" returned the following summary:
In Roblox, a `Pose`'s `EasingStyle` and `EasingDirection` apply **between the current keyframe and the next keyframe**[1][2]. 

According to the official Roblox documentation and Creator Hub:
* **The Transition Direction:** The easing style controls how a pose transitions **from one keyframe to the next** in a `KeyframeSequence`[1]. Specifically, setting an easing style on *Pose A* dictates how the animation interpolates as it moves *away* from Pose A toward the *next* keyframe (Pose B)[3].
* **How it works with `EasingDirection`:** For asymmetric styles (like `Elastic`, `Bounce`, or `CubicV2`), the `EasingDirection` further modifies this span[1][2]:
  * **Out:** The easing curve is applied in the forward direction **from the current keyframe to the next**[2].
  * **In:** The curve is reversed, becoming linear as it approaches the *next* keyframe[2]. 

*(Note: If you are working inside the Roblox Animation Editor, clicking on a keyframe's pose and changing its easing style applies that style to the span leading **forward** to the subsequent keyframe).*

Sources:
[1] [roblox.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHrvpzost9yOreqF341rEVFgGPg4fQpcdLeeR5qhGwRYa8P5VslVLDptBNLqciJ2u7Xzr2Tw2tlSzir8ZTmxUDjxQMn2McXmhdUAer7QjZEF25U6adee8k50WywDsK7gKplaMWIKXOdDzrbi2F_NbHylCqxa8wij1m_Ffo=)
[2] [github.io](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGCT5qY-jsQBQMjZYzXqXoGHGnfEQCKS8o-78MJOkD2o-9FWJDOyfprNiZzK64YyRVEAXXabAsmTy2bUifzYLsP76L64BDlTZcKXGMZFXXc2xXQ6GjWe1A7nOUIXm9j5rwcma4l2oLC2z2l-oq9c5ltCXyPvl8pGyw=)
[3] [roblox.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF4cFZUuFfOnjb_iemE-2PsAl8E2nJsCkNtrTTY4oyY-H7vh2wm1LqZa0VP9nh-Tr1mCCLTc0YLKHVqaSojskFEwh8OaJFU86Nkx0hqmcIAhYj1AtMnMqfkSAc9ucPUBv7pvc4CHKCCh0aIJuGkeIumeQ==)

Note: Source URLs are HTTP redirects; check where they resolve if you need the direct link.