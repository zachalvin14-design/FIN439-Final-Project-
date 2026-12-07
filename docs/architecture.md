# Phase 1 architecture

- `app.py` remains the Streamlit entry point. It contains the default asset-class assumptions and portfolio displays.
- `analytics.py` computes portfolio return, volatility, mandate verdicts, and constrained minimum-volatility weights. `stress.py` evaluates scenarios, portfolio turnover, and modeled trading costs. `committee.py` applies the existing portfolio recommendation rules.
- `signal_data.py` checks publication and revision timestamps on optional source-attested uploads. `part_two.py` renders the signal, stress, and committee components.
- `corporate/deere_project.py` forecasts Deere's statements, discounts Equipment Operations FCFF, values Financial Services using a price-to-book assumption, and bridges to equity value per share. JSON assumptions and peers and source documentation accompany it.
- `tests/` contains the inherited Meridian tests. `corporate/test_model.py` contains the inherited Deere regression cases. The CLI writes audit outputs to an explicit directory. `docs/reference/` holds historical material and `docs/transcripts/` is reserved for future capstone transcripts.

The dashboard and Deere engine run independently in Phase 1. Phase 2 should first define which dated Deere outputs are relevant to allocation, how Deere exposure maps into the supported asset universe, and how portfolio constraints apply to a proposed position. The AI reviewer and two-part capstone recommendation are later work.
