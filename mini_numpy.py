from ndarray import ndarray

class MiniNumpy:
    def __init__(self, data: list | tuple):
        self.data = data

    def array(self, data):
        """Create an ndarray object from data"""
        return ndarray(data)


    
    def arange(self, start, stop=None, step=1):
        """Generate a range of numbers (like numpy.arange)"""
        if stop is None:
            start, stop = 0, start
        return ndarray(list(range(start, stop, step)))


    def zeros(self, shape):
        """Return an array filled with zeros"""
        if isinstance(shape, int):
            return ndarray([0] * shape)
        elif isinstance(shape, tuple):
            def zeros_nested(s):
                if len(s) == 1:
                    return [0] * s[0]
                return [zeros_nested(s[1:]) for _ in range(s[0])]
            return ndarray(zeros_nested(shape))

    def ones(self, shape):
        """Return an array filled with ones"""
        if isinstance(shape, int):
            return ndarray([1] * shape)
        elif isinstance(shape, tuple):
            def ones_nested(s):
                if len(s) == 1:
                    return [1] * s[0]
                return [ones_nested(s[1:]) for _ in range(s[0])]
            return ndarray(ones_nested(shape))