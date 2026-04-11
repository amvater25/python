import pytest
from television import Television

class Test_Television:
    def test_init(self):
        tv = Television()
        assert str(tv) == "Power = False, Channel = 0, Volume = 0."

    def test_power(self):
        tv = Television()
        tv.power()
        assert "Power = True" in str(tv)
        tv.power()
        assert "Power = False" in str(tv)

    def test_on_mute(self):
        tv = Television()
        tv.power()
        tv.mute()
        assert tv.get_mute()
        tv.mute()
        assert not tv.get_mute()

    def test_off_mute(self):
        tv = Television()
        tv.mute()
        assert not tv.get_mute()

    def test_off_unmuted(self):
        tv = Television()
        assert not tv.get_mute()
    
    def test_off_muted(self):
        tv = Television()
        tv.power()
        tv.mute()
        tv.power()
        assert tv.get_mute()

    def test_on_channel_up(self):
        tv = Television()
        tv.power()
        tv.channel_up()
        assert "Channel = 1" in str(tv)
        tv.channel_up()
        tv.channel_up()
        assert "Channel = 3" in str(tv)
        tv.channel_up()
        assert "Channel = 0" in str(tv)

    def test_off_channel_up(self):
        tv = Television()
        tv.channel_up()
        assert "Channel = 0" in str(tv)

    def test_channel_down_wrap(self):
        tv = Television()
        tv.power()
        tv.channel_down()
        assert "Channel = 3" in str(tv)

    def test_channel_down(self):
        tv = Television()
        tv.power()
        tv.channel_down()
        tv.channel_down()
        assert "Channel = 2" in str(tv)
        
    def test_off_channel_down(self):
        tv = Television()
        tv.channel_down()
        assert "Channel = 0" in str(tv)
        tv.channel_down()
        assert "Channel = 0" in str(tv)

    def test_volume_up(self):
        tv = Television()
        tv.power()
        tv.volume_up()
        assert "Volume = 1" in str(tv)

    def test_volume_up_muted(self):
        tv = Television()
        tv.power()
        tv.volume_up()
        tv.mute()
        assert tv.get_mute()
        tv.volume_up()
        assert "Volume = 2" in str(tv)
        assert not tv.get_mute()

    def test_volume_up_past_max(self):
        tv = Television()
        tv.power()
        tv.volume_up()
        tv.volume_up()
        assert "Volume = 2" in str(tv)
        tv.volume_up()
        assert "Volume = 2" in str(tv)

    def test_volume_up_off(self):
        tv = Television()
        tv.volume_up()
        assert "Volume = 0" in str(tv)
        tv.volume_up()
        assert "Volume = 0" in str(tv)

    def test_volume_down(self):
        tv = Television()
        tv.power()
        tv.volume_up()
        tv.volume_up()
        assert "Volume = 2" in str(tv)
        tv.volume_down()
        assert "Volume = 1" in str(tv)

    def test_volume_down_muted(self):
        tv = Television()
        tv.power()
        tv.volume_up()
        tv.volume_up()
        assert "Volume = 2" in str(tv)
        tv.mute()
        assert tv.get_mute()
        tv.volume_down()
        assert "Volume = 1" in str(tv)
        assert not tv.get_mute()

    def test_volume_down_past_min(self):
        tv = Television()
        tv.power()
        tv.volume_up()
        tv.volume_up()
        assert "Volume = 2" in str(tv)
        tv.volume_down()
        tv.volume_down()
        assert "Volume = 0" in str(tv)
        tv.volume_down()
        assert "Volume = 0" in str(tv)
        

    def test_volume_down_off(self):
        tv = Television()
        tv.volume_down()
        assert "Volume = 0" in str(tv)


    
