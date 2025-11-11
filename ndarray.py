class ndarray:
    """
    A mini version of numpy ndarray
    """

    def __init__(self, data):
        """
        Convert to list
        """
        self.data = self._to_list(data)
        self.shape = self._get_shape(data)

    def _to_list(self, data):
        """ "
        convert to list no matter how nested the input is
        """
        if isinstance(data, (list, tuple)):
            return [
                self._to_list(x) if isinstance(x, (list, tuple)) else x for x in data
            ]
        return data

    def _get_shape(self, data):
        """
        Get the shape of the array be it in nested list
        """
        return (
            (len(data),) + self._get_shape(data[0])
            if data
            else (0,) if isinstance(data, list) else ()
        )

    def __repr__(self):
        return f"ndarray(shape={self.shape}, data={self.data})"
