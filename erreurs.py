class PileVideError(Exception):
    def __init__(self,message=None):
        super.__init__(message)

class FileVideError(Exception):
    def __init__(self,message=None):
        super.__init__(message)

class MouvementInvalideError(Exception):
    def __init__(self,message=None):
        super.__init__(message)

class CarteCacheeError(Exception):
    def __init__(self,message=None):
        super.__init__(message)