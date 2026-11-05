# How the project works, in flows

## One hour of the council

```mermaid
flowchart TD
    T[Every 5 minutes: market data for each asset] --> A[Agents read their data]
    A --> Q{Top of the hour?}
    Q -- no --> P[Open positions are managed on paper]
    Q -- yes --> B[Council meeting]
    B --> V[Vote by family: consensus, majority or none]
    V --> D[Challenger agent attacks the leading thesis]
    D --> C[Manager agent rules on entries and open positions]
    C --> F[Frozen account] & E[Learning account]
    V --> K[Baseline accounts, no AI]
    F & E & K --> P
```

## How the project improves

```mermaid
flowchart LR
    R[Results and code] --> CR[Critic agent: twice a day]
    CR --> MG[Review agent checks each critique against the data]
    MG --> DEC{Does it touch a vote or a risk rule?}
    DEC -- no --> BUILD[Small change, tested, reviewed by a person]
    DEC -- yes --> NEXT[Waits for the next test period]
    BUILD --> R
    NEXT --> PRE[Published before the period starts]
    PRE --> R
```
