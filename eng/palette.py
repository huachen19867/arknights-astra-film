from functools import cache


@cache
def color(hexcode):
    return tuple(bytes.fromhex(hexcode)[::-1])


ACTS = {
    'ash': '171828 5b637c ff7843 ffb979',
    'lungmen': '060c23 224975 50daff ff1636',
    'glory': '160f2a 78466c ffac35 fffacf',
    'abyss': '030c25 06487a 21e5ff e40944',
    'yan': '639f9e fff2cc 167773 efb644',
    'orbit': '03071e 36468b 63cfff ffffff',
    'storm': '110f20 661c33 97f8ff ff423f',
    'dawn': '202b48 948699 ffc788 fff5d4',
}


OPERATORS = {
    'amiya': '654052 2a1c36 192745 32cfff b9ffff',
    'chen': '283365 10132d 15254a f31239 ff9684',
    'mlynar': 'f3d392 936449 242334 ffad29 fffad4',
    'nearl2': 'ffe5b7 aa7452 f4ece1 ffb23b fffadc',
    'kaltsit': 'e0e6cc 718578 f2f4e3 a3e21f eaffad',
    'logos': '31324a 101526 293960 7199eb fceac8',
    'wisadel': 'e3d8d9 897783 242835 e9243d ffad93',
    'texas2': '454b69 181d30 282740 394de9 e3efff',
    'skadi2': 'e6e5ff 7076a0 b30637 ff164a 61ebff',
    'muelsyse': 'e0e9bf 67958c eef8dc 6adfff fff9b1',
    'shu': '20585b 102940 e9f7ed 38dac2 ffd468',
    'virtuosa': '252436 101321 e7e2df 9483ea fff0df',
}
