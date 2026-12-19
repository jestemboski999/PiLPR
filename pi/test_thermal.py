"""Regression test for the callback, with synthetic post-detection data."""
from pathlib import Path
import ast, time
from types import SimpleNamespace as S
from unittest.mock import Mock
tree = ast.parse(Path(__file__).with_name('lpr.py').read_text(encoding='utf-8'))
names = {'_podglad_potrzebny', 'app_callback'}
LprState = object
exec(compile(ast.Module(body=[f for f in tree.body if getattr(f, 'name', None) in names], type_ignores=[]), 'lpr.py', 'exec'))
_diag_ref = {'app': S(_ekran_wyl=True)}
_stat_cb_count = _pierscien_brak = 0
_kamera_klatka = 10
_PTS_KLATKA_NS = 100
_pierscien = {1: 1}
main = S(shape=(1296, 2304, 3))
low = S(shape=(720, 1280, 3))
_pierscien_wez = Mock(return_value=main)
_klatka_rgb_z_bufora = Mock(return_value=low)
get_caps_from_pad = Mock(return_value=('RGB', 1280, 720))
_diag_zapisz_locie = Mock()
_manual_capture_tick = Mock()
_dets_surowe = lambda d, *a: d
_scal_polowki_tablic = lambda d, *a: d
_ae_plate_tick = Mock()
_cb_zapisz_czas = Mock()
RADAR_CFG = {'tryb': True}
_radar_dets_hist = []
_radar_zdarzenie = None
PLATE_MIN_CONF = 0.53
_nakladka_podaj = Mock()
_hud_migawka = Mock()
det = Mock()
det.get_label.return_value = 'license_plate'
det.get_confidence.return_value = 0.95
det.get_objects_typed.return_value = []
det.get_bbox.return_value = S(xmin=lambda: 0.1, ymin=lambda: 0.2, width=lambda: 0.1, height=lambda: 0.05)
hailo = Mock()
hailo.get_roi_from_buffer.return_value.get_objects_typed.return_value = [det]
u = S(use_frame=True, web_server=S(_viewers=0), get_count=lambda: 1, track_mgr=S(tracks={}, update=Mock(), notifications=[]), web_ip='', web_start_mono=0)

def tick():
    app_callback(Mock(), S(pts=100), u)

def test_camera_path():
    global _stat_cb_count, _pierscien_brak
    _stat_cb_count = _pierscien_brak = 0
    _radar_dets_hist.clear()
    for mock in (_klatka_rgb_z_bufora, _nakladka_podaj, u.track_mgr.update, _manual_capture_tick, _ae_plate_tick):
        mock.reset_mock()
    _diag_ref['app']._ekran_wyl = True
    u._ostatnia_migawka = -1
    tick()
    assert _nakladka_podaj.call_count == 1
    u._ostatnia_migawka = time.monotonic() + 1
    for i in range(30):
        tick()
    assert _klatka_rgb_z_bufora.call_count == 1 and _nakladka_podaj.call_count == 1
    assert all((c.args[1] is main and c.args[0][0][1] == 'license_plate' for c in u.track_mgr.update.call_args_list))
    _pierscien_wez.return_value = None
    tick()
    assert u.track_mgr.update.call_args.args[1] is low and _pierscien_brak == 1
    _pierscien_wez.return_value = main
    u.web_server._viewers = 1
    tick()
    assert _nakladka_podaj.call_count == 2
    u.web_server._viewers = 0
    _diag_ref['app']._ekran_wyl = False
    tick()
    assert _nakladka_podaj.call_count == 3
    assert len(_radar_dets_hist) == u.track_mgr.update.call_count == _manual_capture_tick.call_count == _ae_plate_tick.call_count == _stat_cb_count == 34
import os, subprocess
from unittest.mock import patch
_get_output_name = lambda: 'DSI-2'
_wayland_env = lambda: {}
cls = next((n for n in tree.body if getattr(n, 'name', None) == 'LprApp'))
exec(compile(ast.Module(body=[n for n in tree.body + cls.body if getattr(n, 'name', None) in ('_ekran_zgaszony_na_starcie', '_ekran_tick')], type_ignores=[]), 'test', 'exec'))

def test_display_power():
    global _alert_until
    with patch.dict(os.environ, {'LPR_HEADLESS': ''}):
        for rep, expected in [('DSI-2 off\n', True), ('DSI-2 on\nHDMI-A-1 off\n', False), ('', False)]:
            with patch.object(subprocess, 'check_output', return_value=rep):
                assert _ekran_zgaszony_na_starcie() is expected
        with patch.object(subprocess, 'check_output', side_effect=FileNotFoundError):
            assert not _ekran_zgaszony_na_starcie()
    app = S(_ekran_wyl=True, _ekran_wyl_t=100, _ekran_dotyk_t=0, _ekran_ustaw=Mock())
    _alert_until = 0
    _ekran_tick(app, 102)
    app._ekran_ustaw.assert_not_called()
    app._ekran_dotyk_t = 101
    _ekran_tick(app, 102)
    app._ekran_ustaw.assert_called_once_with(True)
    app._ekran_ustaw.reset_mock()
    app._ekran_dotyk_t = 0
    _alert_until = time.monotonic() + 10
    _ekran_tick(app, 102)
    app._ekran_ustaw.assert_called_once_with(True)
if __name__ == '__main__':
    test_camera_path()
    test_display_power()
    print('OK: tracker, radar, AE, preview, screen power and wake')
