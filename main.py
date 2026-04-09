from fastapi import FastAPI
from src.scoring_service.schemas import TicketRequest, TicketScore
from src.scoring_service.scorer import score_ticket

app = FastAPI(title="Ticket Scoring Service")


@app.post("/score", response_model=TicketScore)
def score(request: TicketRequest) -> TicketScore:
    return score_ticket(request)