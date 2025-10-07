from src.lending_system.models.loan_offer import Offer
from src.lending_system.models.loan_request import Request
from src.lending_system.schemas.loan import LoanDetails

def loan_params(request: Request, offer: Offer):
    '''return params required to create Object of Loan class model.'''
    
    #calculate EMI
    r = offer.interest / (12 * 100)
    emi = offer.amount * r * (1 + r)** offer.duration / ((1 + r)** offer.duration - 1)

    params = {'borrower_id': request.borrower_id,
    'lender_id': offer.lender_id,
    'amount': offer.amount, 'interest':offer.interest, 'duration': offer.duration, 'emi': round(emi, 2)}
    
    return LoanDetails(**params)