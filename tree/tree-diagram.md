# Daily Reflection Tree — Visual Diagram

```mermaid
flowchart TD
    START([START\nGood evening. Take 5 minutes.])
    START --> A1_OPEN

    A1_OPEN[" Q1: How are you walking in the door right now?\nTired but satisfied / Buzzing / Relieved / Heavy and drained"]
    A1_OPEN --> A1_D1{Day type?}

    A1_D1 -->|Good day| A1_Q6
    A1_D1 -->|Hard day| A1_Q6

    A1_Q6["Q2 ★ AXIS 1 HOOK\nYou made a mistake. Nobody has noticed yet.\nWhat actually goes through your mind?"]
    A1_Q6 --> A1_D_Q6{Integrity check}

    A1_D_Q6 -->|Own it / Ask teammate| A1_Q4_HIGH
    A1_D_Q6 -->|Stay quiet / Fix silently| A1_Q4_LOW

    A1_Q4_HIGH["Q3 — Accountable Path\nYou gave everything to a piece of work.\nTold it needs changes. What happened first?"]
    A1_Q4_LOW["Q3 — Avoidant Path\nYou gave everything to a piece of work.\nTold it needs changes. What did you do?"]

    A1_Q4_HIGH --> A1_D_Q4H{Branch}
    A1_Q4_LOW --> A1_D_Q4L{Branch}

    A1_D_Q4H -->|Asked for clarity| A1_R_INT1["Growth path\nYou chose growth over compliance."]
    A1_D_Q4H -->|Defended it| A1_R_INT2["Held ground\nWas it right, or just hard to be wrong?"]
    A1_D_Q4H -->|Changed quietly| A1_R_INT3["Stayed invisible\nYour view deserved to be heard."]
    A1_D_Q4L -->|Asked for clarity| A1_R_RECOVER["Recovery\nLeaning in is where confidence builds."]
    A1_D_Q4L -->|Defended or changed quietly| A1_R_EXT1[" Heavy load\nOne honest conversation could lighten this."]

    A1_R_INT1 --> B12["BRIDGE 1→2\nYou showed up for yourself.\nNow — how did you show up for others?"]
    A1_R_INT2 --> B12
    A1_R_INT3 --> B12
    A1_R_RECOVER --> B12
    A1_R_EXT1 --> B12

    B12 --> A2_Q7

    A2_Q7["Q4 AXIS 2 HOOK\nYou did most of the work.\nCredit was split equally. What do you do?"]
    A2_Q7 --> A2_D_Q7{Entitlement check}

    A2_D_Q7 -->|Let it go / Raise the system issue| A2_Q3
    A2_D_Q7 -->|Tell manager / Stay silent| A2_Q1

    A2_Q3[" Q5 — Contribution Path\nTeammate making a clear mistake.\nBe honest — what did you actually do?"]
    A2_Q1[" Q5 — Entitlement Path\nYour work went unnoticed today.\nWhat actually happened inside you?"]

    A2_Q3 --> A2_D_Q3{Contribution check}
    A2_Q1 --> A2_D_Q1{Recognition check}

    A2_D_Q3 -->|Corrected or Explained| A2_R_S1["Real teammate\nThe kind people quietly depend on."]
    A2_D_Q3 -->|Did it myself| A2_R_S2["Fixed, not taught\nHelp means letting them learn."]
    A2_D_Q3 -->|Stayed silent| A2_R_W1[" Gave up on them\nHonesty is the most respectful thing."]
    A2_D_Q1 -->|Spoke up or Reflected| A2_R_C1[" Feedback over applause\nThat is what makes work better."]
    A2_D_Q1 -->|Frustrated or Waited| A2_R_E1["Recognition gap\nEnergy spent waiting cannot close the gap."]

    A2_R_S1 --> B23[" BRIDGE 2→3\nYou showed up for your team.\nNow — how wide was your lens?"]
    A2_R_S2 --> B23
    A2_R_W1 --> B23
    A2_R_C1 --> B23
    A2_R_E1 --> B23

    B23 --> A3_Q5

    A3_Q5[" Q6 AXIS 3 HOOK\nYou have explained something 3 times.\nThey still look lost. What do you actually do?"]
    A3_Q5 --> A3_D_Q5{Patience check}

    A3_D_Q5 -->|Changed approach or Simplified| A3_Q2W
    A3_D_Q5 -->|Gave up or Repeated| A3_Q2S

    A3_Q2W[" Q7 — Wide Path\nWhen your team was around today,\nwhat was your natural default?"]
    A3_Q2S[" Q7 — Self Path\nWhen your team was around today,\nwhat was your natural default?"]

    A3_Q2W --> A3_D_Q2W{Radius check}
    A3_Q2S --> A3_D_Q2S{Radius check}

    A3_D_Q2W -->|Checked in or Learned from others| A3_R_W1[" Kept world open\nYou kept your compass wide."]
    A3_D_Q2W -->|Kept to self| A3_R_W2[" Steady balance\nMore connected than you think."]
    A3_D_Q2S -->|Kept to self| A3_R_S1[" Survival mode\nChoice or default? Worth knowing."]
    A3_D_Q2S -->|Checked in| A3_R_S2[" Flicker of awareness\nThat thread is worth pulling tomorrow."]

    A3_R_W1 --> SUM1["SUMMARY A\nFull day. The kind that compounds."]
    A3_R_W2 --> SUM2["SUMMARY B\nSteady consistency. Careers are built on this."]
    A3_R_S1 --> SUM3["SUMMARY C\nTight day. But real choices were made."]
    A3_R_S2 --> SUM4["SUMMARY D\nMostly your world. Find one more moment tomorrow."]

    SUM1 --> END1(["END — Go rest. You earned it."])
    SUM2 --> END2(["END — Same question tomorrow, different you."])
    SUM3 --> END3(["END — Sleep on it. Something usually shifts."])
    SUM4 --> END4(["END — See you tomorrow."])

    style START fill:#1a1a2e,color:#fff
    style A1_Q6 fill:#2d1b4e,color:#fff
    style A2_Q7 fill:#1a3a2e,color:#fff
    style A3_Q5 fill:#3a1a1a,color:#fff
    style B12 fill:#34495e,color:#fff
    style B23 fill:#34495e,color:#fff
```

---

## Legend

|Node Type | Purpose |
|--------|-----------|---------|
| Question | Employee picks from fixed options |
| Reflection | Personalised insight based on path taken |
| Bridge | Transitions between axes with context |
| Summary | End-of-session synthesis of full path |
| Hook question | Strongest, most engaging question per axis |

---

## Axis Summary

| Axis | Core Test | Spectrum |
|------|-----------|---------|
| Axis 1 — Locus | Did you own your day or let it own you? | Victim ←→ Victor |
| Axis 2 — Orientation | Did you give or wait to receive? | Entitlement ←→ Contribution |
| Axis 3 — Radius | Did you think about yourself or others? | Self-centric ←→ Altrocentric |

---

## Node Count

| Type | Count |
|------|-------|
| Start / End | 5 |
| Questions | 10 |
| Decision nodes | 10 |
| Reflection nodes | 14 |
| Bridge nodes | 10 |
| Summary nodes | 4 |
| **Total** | **53** |

## Public link access of Mermaid Diagram-
https://mermaid.ai/d/b63b532a-2181-4321-ab0c-5e37ba9bd911


