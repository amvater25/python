class Television:
    MIN_VOLUME = 0
    MAX_VOLUME = 2
    MIN_CHANNEL = 0
    MAX_CHANNEL = 3

    def __init__(self, status = False, muted = False, volume = 0, channel = 0):
        self.__status = status
        self.__muted = muted
        self.__volume = volume
        self.__channel = channel 

    def power(self):
        self.__status = not self.__status
    
    def mute(self):
        if self.__status == True:
            self.__muted = not self.__muted

    def channel_up(self):
        if self.__status == True:
            if self.__channel < Television.MAX_CHANNEL:
                self.__channel += 1
            else:
                self.__channel = Television.MIN_CHANNEL

    def channel_down(self):
        if self.__status == True:
            if self.__channel > Television.MIN_CHANNEL:
                self.__channel -= 1
            else:
                self.__channel = Television.MAX_CHANNEL

    def volume_up(self):
        if self.__status == True:
            if self.__volume < Television.MAX_VOLUME:
                self.__volume += 1
                self.__muted = False


    def volume_down(self):
        if self.__status == True:
            if self.__volume > Television.MIN_VOLUME:
                self.__volume -= 1
                self.__muted = False

    def __str__(self):
        return f"Power = {self.__status}, Channel = {self.__channel}, Volume = {self.__volume}."

