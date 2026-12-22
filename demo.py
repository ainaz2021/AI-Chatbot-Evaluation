def evaluate(response,required):
    return {'nonempty':bool(response.strip()),'required_terms':all(t.casefold() in response.casefold() for t in required)}
if __name__=='__main__':
    print(evaluate('Reset your password in Settings.', ['password','settings']))
    print(evaluate('', ['password']))
