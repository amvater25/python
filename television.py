class Television:
    """
     A class that models a basic television.

     Attributes:
        __status (bool): Power state of the TV (True = on, False = off)
        __muted (bool): Whether the TV is muted
        __volume (int): Current volume level
        __channel (int): Current channel number

     Methods allow the user to power the TV on/off, change channels,
     adjust volume, and mute/unmute the sound.
    """

    MIN_VOLUME = 0 
    MAX_VOLUME = 2
    MIN_CHANNEL = 0
    MAX_CHANNEL = 3

    def __init__(self, status: bool = False, muted: bool = False, volume: int = 0, channel:int = 0) -> None:
        """
        Initializes a Television object with the given power status, mute state,
        volume level, and channel number.

        Parameters:
        :param status: Initial state of the power status of the tv. (True = On False = Off)
        :param muted: Initial state of the mute state of the tv. (True = Muted False = Not Muted)
        :param volume: Initial volume level of the tv. 
        :param channel: Initial channel number of the tv. 
        """
        self.__status = status
        self.__muted = muted
        self.__volume = volume
        self.__channel = channel 

    def power(self) -> None: 
        """
        Toggles the power status of the tv. (True = On, False = Off)
        """
        self.__status = not self.__status

    
    def mute(self) -> None:
        """
        Toggles the mute state of the tv. (True = Muted, False = Not Muted)
        """
        if self.__status == True:
            self.__muted = not self.__muted

    def get_mute(self) -> bool:
        """
        Returns the mute status of the tv. 
        """
        return self.__muted


    def channel_up(self) -> None:
        """
        Increases the channel by one when the TV is on. If the maximum channel
        is reached, wraps around to the minimum channel.
        """
        if self.__status == True:
            if self.__channel < Television.MAX_CHANNEL:
                self.__channel += 1
            else:
                self.__channel = Television.MIN_CHANNEL

    def channel_down(self) -> None:
        """
        Decreases the channel by one when the TV is on. If the minimum channel
        is reached, wraps around to the maximum channel
        """
        if self.__status == True:
            if self.__channel > Television.MIN_CHANNEL:
                self.__channel -= 1
            else:
                self.__channel = Television.MAX_CHANNEL

    def volume_up(self) -> None:
        """
        Increases the volume by one when the TV is on. If the max volume is 
        reached, the volume will not increase. Unmutes the TV if the volume changes.
        """
        if self.__status == True:
            if self.__volume < Television.MAX_VOLUME:
                self.__volume += 1
                self.__muted = False


    def volume_down(self) -> None:
        """
        Decreseas the volume by one when the TV is on. If the min volume is reached,
        the volume will not decrease. Unmutes the TV if the volume changes.
        """
        if self.__status == True:
            if self.__volume > Television.MIN_VOLUME:
                self.__volume -= 1
                self.__muted = False

    def __str__(self) -> str:
        """
        Formats the return string representation of the TV's power status, channel, and volume.
        """
        return f"Power = {self.__status}, Channel = {self.__channel}, Volume = {self.__volume}."

