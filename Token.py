from dico import *

class Token:
  def __init__(self, type_code, value=None, line=0, column=0):
    self.type_code = type_code
    self.value = value
    self.line = line
    self.column = column

  def __repr__(self):
    token_name = self.get_token_name(self.type_code)
    return f'Token({token_name}, {repr(self.value)}, line={self.line}, column={self.column})'

  def get_token_name(self, token_code):
    for name, code in TOKENS.items():
      if code == token_code:
        return name
    return 'UNKNOWN_TOKEN'
