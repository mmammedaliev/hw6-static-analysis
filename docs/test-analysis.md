# Additional analysis of tests/

# Before

## `vulture tests`

Exit code: 3

```text
tests\ru\hse\client\TestServerClientSystem.py:24: unused method 'server_for_tests' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:21: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:26: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:43: unused variable 'encodedIncorrect' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:47: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:76: unused variable 'encodedIncorrect' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:80: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:101: unused variable 'encodedIncorrect' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:105: unused attribute 'side_effect' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:133: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:137: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:138: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:157: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:161: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:162: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:185: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:189: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:190: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:212: unused variable 'manager' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:318: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:324: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:325: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountModuleData.py:38: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountModuleData.py:69: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountModuleData.py:109: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountModuleData.py:136: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountModuleData.py:137: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountModuleData.py:169: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountModuleData.py:218: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountModuleData.py:249: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:23: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:27: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:48: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:52: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:68: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:72: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:73: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:74: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:92: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:96: unused attribute 'side_effect' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:118: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:122: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:123: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:144: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:148: unused attribute 'activeSession' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:165: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:169: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:170: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:190: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:194: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:195: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:214: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:218: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:219: unused attribute 'side_effect' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:22: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:27: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:28: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:44: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:49: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:50: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:51: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:78: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:83: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:84: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:107: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:112: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:113: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:129: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:134: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:135: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:136: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:153: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:159: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:160: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:161: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:184: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:190: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:191: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:192: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:193: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:194: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:223: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:228: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:229: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:253: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:259: unused attribute 'side_effect' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:263: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:264: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:265: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:292: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:293: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:319: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:320: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:321: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:339: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:347: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:348: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:349: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:351: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:371: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:376: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:377: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:378: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:400: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:406: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:407: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:408: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:409: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:410: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:437: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:443: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:444: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:471: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:477: unused attribute 'side_effect' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:481: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:482: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:483: unused attribute 'return_value' (60% confidence)
```

## `bandit -r tests -f json`

Exit code: 1

```text
B101 assert_used: 142
  tests\ru\hse\client\TestServerClientSystem.py:80
  tests\ru\hse\client\TestServerClientSystem.py:81
  tests\ru\hse\client\TestServerClientSystem.py:96
  tests\ru\hse\client\TestServerClientSystem.py:97
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:35
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:36
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:37
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:62
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:63
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:67
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:68
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:91
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:92
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:93
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:94
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:95
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:119
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:120
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:122
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:124
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:125
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:148
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:149
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:173
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:174
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:176
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:177
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:178
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:202
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:203
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:205
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:206
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:207
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:220
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:221
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:222
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:224
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:235
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:236
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:237
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:239
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:250
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:251
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:252
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:254
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:269
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:270
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:272
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:274
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:276
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:290
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:291
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:292
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:293
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:294
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:307
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:308
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:309
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:310
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:311
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:338
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:339
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:340
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:341
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:342
  tests\ru\hse\client\TestServerlessAccountModuleData.py:27
  tests\ru\hse\client\TestServerlessAccountModuleData.py:28
  tests\ru\hse\client\TestServerlessAccountModuleData.py:29
  tests\ru\hse\client\TestServerlessAccountModuleData.py:49
  tests\ru\hse\client\TestServerlessAccountModuleData.py:50
  tests\ru\hse\client\TestServerlessAccountModuleData.py:51
  tests\ru\hse\client\TestServerlessAccountModuleData.py:52
  tests\ru\hse\client\TestServerlessAccountModuleData.py:53
  tests\ru\hse\client\TestServerlessAccountModuleData.py:81
  tests\ru\hse\client\TestServerlessAccountModuleData.py:82
  tests\ru\hse\client\TestServerlessAccountModuleData.py:83
  tests\ru\hse\client\TestServerlessAccountModuleData.py:97
  tests\ru\hse\client\TestServerlessAccountModuleData.py:98
  tests\ru\hse\client\TestServerlessAccountModuleData.py:99
  tests\ru\hse\client\TestServerlessAccountModuleData.py:120
  tests\ru\hse\client\TestServerlessAccountModuleData.py:121
  tests\ru\hse\client\TestServerlessAccountModuleData.py:122
  tests\ru\hse\client\TestServerlessAccountModuleData.py:149
  tests\ru\hse\client\TestServerlessAccountModuleData.py:150
  tests\ru\hse\client\TestServerlessAccountModuleData.py:151
  tests\ru\hse\client\TestServerlessAccountModuleData.py:152
  tests\ru\hse\client\TestServerlessAccountModuleData.py:153
  tests\ru\hse\client\TestServerlessAccountModuleData.py:180
  tests\ru\hse\client\TestServerlessAccountModuleData.py:183
  tests\ru\hse\client\TestServerlessAccountModuleData.py:186
  tests\ru\hse\client\TestServerlessAccountModuleData.py:201
  tests\ru\hse\client\TestServerlessAccountModuleData.py:204
  tests\ru\hse\client\TestServerlessAccountModuleData.py:207
  tests\ru\hse\client\TestServerlessAccountModuleData.py:228
  tests\ru\hse\client\TestServerlessAccountModuleData.py:229
  tests\ru\hse\client\TestServerlessAccountModuleData.py:230
  tests\ru\hse\client\TestServerlessAccountModuleData.py:231
  tests\ru\hse\client\TestServerlessAccountModuleData.py:232
  tests\ru\hse\client\TestServerlessAccountModuleData.py:260
  tests\ru\hse\client\TestServerlessAccountModuleData.py:261
  tests\ru\hse\client\TestServerlessAccountModuleData.py:262
  tests\ru\hse\client\TestServerlessAccountModuleData.py:272
  tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:36
  tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:37
  tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:62
  tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:86
  tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:111
  tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:136
  tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:137
  tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:138
  tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:157
  tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:158
  tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:159
  tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:180
  tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:207
  tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:208
  tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:236
  tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:237
  tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:238
  tests\ru\hse\client\TestServerlessClientIntegrationData.py:38
  tests\ru\hse\client\TestServerlessClientIntegrationData.py:66
  tests\ru\hse\client\TestServerlessClientIntegrationData.py:67
  tests\ru\hse\client\TestServerlessClientIntegrationData.py:100
  tests\ru\hse\client\TestServerlessClientIntegrationData.py:101
  tests\ru\hse\client\TestServerlessClientIntegrationData.py:123
  tests\ru\hse\client\TestServerlessClientIntegrationData.py:147
  tests\ru\hse\client\TestServerlessClientIntegrationData.py:176
  tests\ru\hse\client\TestServerlessClientIntegrationData.py:177
  tests\ru\hse\client\TestServerlessClientIntegrationData.py:212
  tests\ru\hse\client\TestServerlessClientIntegrationData.py:242
  tests\ru\hse\client\TestServerlessClientIntegrationData.py:281
  tests\ru\hse\client\TestServerlessClientIntegrationData.py:306
  tests\ru\hse\client\TestServerlessClientIntegrationData.py:307
  tests\ru\hse\client\TestServerlessClientIntegrationData.py:308
  tests\ru\hse\client\TestServerlessClientIntegrationData.py:333
  tests\ru\hse\client\TestServerlessClientIntegrationData.py:364
  tests\ru\hse\client\TestServerlessClientIntegrationData.py:392
  tests\ru\hse\client\TestServerlessClientIntegrationData.py:393
  tests\ru\hse\client\TestServerlessClientIntegrationData.py:426
  tests\ru\hse\client\TestServerlessClientIntegrationData.py:457
  tests\ru\hse\client\TestServerlessClientIntegrationData.py:459
  tests\ru\hse\client\TestServerlessClientIntegrationData.py:499
B105 hardcoded_password_string: 33
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:20
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:42
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:75
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:100
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:132
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:156
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:184
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:317
  tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:22
  tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:47
  tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:67
  tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:91
  tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:117
  tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:143
  tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:164
  tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:189
  tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:213
  tests\ru\hse\client\TestServerlessClientIntegrationData.py:21
  tests\ru\hse\client\TestServerlessClientIntegrationData.py:43
  tests\ru\hse\client\TestServerlessClientIntegrationData.py:77
  tests\ru\hse\client\TestServerlessClientIntegrationData.py:106
  tests\ru\hse\client\TestServerlessClientIntegrationData.py:128
  tests\ru\hse\client\TestServerlessClientIntegrationData.py:152
  tests\ru\hse\client\TestServerlessClientIntegrationData.py:183
  tests\ru\hse\client\TestServerlessClientIntegrationData.py:222
  tests\ru\hse\client\TestServerlessClientIntegrationData.py:252
  tests\ru\hse\client\TestServerlessClientIntegrationData.py:286
  tests\ru\hse\client\TestServerlessClientIntegrationData.py:313
  tests\ru\hse\client\TestServerlessClientIntegrationData.py:338
  tests\ru\hse\client\TestServerlessClientIntegrationData.py:370
  tests\ru\hse\client\TestServerlessClientIntegrationData.py:399
  tests\ru\hse\client\TestServerlessClientIntegrationData.py:436
  tests\ru\hse\client\TestServerlessClientIntegrationData.py:470
B110 try_except_pass: 2
  tests\ru\hse\client\TestServerClientSystem.py:53
  tests\ru\hse\client\TestServerClientSystem.py:65
B311 blacklist: 2
  tests\ru\hse\client\TestServerClientSystem.py:73
  tests\ru\hse\client\TestServerClientSystem.py:87
B404 blacklist: 1
  tests\ru\hse\client\TestServerClientSystem.py:5
B603 subprocess_without_shell_equals_true: 1
  tests\ru\hse\client\TestServerClientSystem.py:35
B607 start_process_with_partial_path: 1
  tests\ru\hse\client\TestServerClientSystem.py:35
```

# After

## `vulture tests`

Exit code: 3

```text
tests\ru\hse\client\TestServerClientSystem.py:24: unused method 'server_for_tests' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:21: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:27: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:48: unused variable 'encodedIncorrect' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:55: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:96: unused variable 'encodedIncorrect' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:100: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:131: unused variable 'encodedIncorrect' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:135: unused attribute 'side_effect' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:173: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:177: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:180: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:203: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:207: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:210: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:243: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:247: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:250: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:282: unused variable 'manager' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:428: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:434: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:437: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountModuleData.py:42: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountModuleData.py:87: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountModuleData.py:139: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountModuleData.py:175: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountModuleData.py:176: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountModuleData.py:218: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountModuleData.py:267: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountModuleData.py:310: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:22: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:26: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:54: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:58: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:80: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:84: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:87: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:90: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:111: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:115: unused attribute 'side_effect' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:143: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:147: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:150: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:179: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:183: unused attribute 'activeSession' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:204: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:208: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:211: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:236: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:240: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:243: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:268: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:274: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:277: unused attribute 'side_effect' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:21: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:26: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:29: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:49: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:54: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:57: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:60: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:98: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:103: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:106: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:138: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:143: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:146: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:166: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:171: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:174: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:177: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:198: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:204: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:207: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:210: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:240: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:246: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:249: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:252: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:255: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:258: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:294: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:299: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:302: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:332: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:338: unused attribute 'side_effect' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:342: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:343: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:346: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:377: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:380: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:413: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:416: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:419: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:440: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:449: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:452: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:455: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:458: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:480: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:485: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:488: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:491: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:519: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:525: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:528: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:531: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:534: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:537: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:571: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:577: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:580: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:613: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:619: unused attribute 'side_effect' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:623: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:626: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:627: unused attribute 'return_value' (60% confidence)
```

## `bandit -r tests -f json`

Exit code: 1

```text
B101 assert_used: 142
  tests\ru\hse\client\TestServerClientSystem.py:64
  tests\ru\hse\client\TestServerClientSystem.py:65
  tests\ru\hse\client\TestServerClientSystem.py:79
  tests\ru\hse\client\TestServerClientSystem.py:80
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:38
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:39
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:40
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:72
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:75
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:81
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:84
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:113
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:116
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:117
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:120
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:123
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:152
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:155
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:158
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:161
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:164
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:192
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:195
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:223
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:226
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:229
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:232
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:235
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:264
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:267
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:270
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:273
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:276
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:290
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:293
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:296
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:299
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:310
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:313
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:316
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:319
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:330
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:333
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:336
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:339
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:356
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:359
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:362
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:365
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:368
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:382
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:385
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:388
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:391
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:394
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:408
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:411
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:414
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:417
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:420
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:452
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:455
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:458
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:461
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:464
  tests\ru\hse\client\TestServerlessAccountModuleData.py:27
  tests\ru\hse\client\TestServerlessAccountModuleData.py:30
  tests\ru\hse\client\TestServerlessAccountModuleData.py:33
  tests\ru\hse\client\TestServerlessAccountModuleData.py:57
  tests\ru\hse\client\TestServerlessAccountModuleData.py:58
  tests\ru\hse\client\TestServerlessAccountModuleData.py:61
  tests\ru\hse\client\TestServerlessAccountModuleData.py:64
  tests\ru\hse\client\TestServerlessAccountModuleData.py:67
  tests\ru\hse\client\TestServerlessAccountModuleData.py:99
  tests\ru\hse\client\TestServerlessAccountModuleData.py:102
  tests\ru\hse\client\TestServerlessAccountModuleData.py:105
  tests\ru\hse\client\TestServerlessAccountModuleData.py:121
  tests\ru\hse\client\TestServerlessAccountModuleData.py:124
  tests\ru\hse\client\TestServerlessAccountModuleData.py:127
  tests\ru\hse\client\TestServerlessAccountModuleData.py:152
  tests\ru\hse\client\TestServerlessAccountModuleData.py:153
  tests\ru\hse\client\TestServerlessAccountModuleData.py:156
  tests\ru\hse\client\TestServerlessAccountModuleData.py:188
  tests\ru\hse\client\TestServerlessAccountModuleData.py:189
  tests\ru\hse\client\TestServerlessAccountModuleData.py:192
  tests\ru\hse\client\TestServerlessAccountModuleData.py:195
  tests\ru\hse\client\TestServerlessAccountModuleData.py:198
  tests\ru\hse\client\TestServerlessAccountModuleData.py:229
  tests\ru\hse\client\TestServerlessAccountModuleData.py:232
  tests\ru\hse\client\TestServerlessAccountModuleData.py:235
  tests\ru\hse\client\TestServerlessAccountModuleData.py:250
  tests\ru\hse\client\TestServerlessAccountModuleData.py:253
  tests\ru\hse\client\TestServerlessAccountModuleData.py:256
  tests\ru\hse\client\TestServerlessAccountModuleData.py:279
  tests\ru\hse\client\TestServerlessAccountModuleData.py:280
  tests\ru\hse\client\TestServerlessAccountModuleData.py:283
  tests\ru\hse\client\TestServerlessAccountModuleData.py:286
  tests\ru\hse\client\TestServerlessAccountModuleData.py:289
  tests\ru\hse\client\TestServerlessAccountModuleData.py:321
  tests\ru\hse\client\TestServerlessAccountModuleData.py:324
  tests\ru\hse\client\TestServerlessAccountModuleData.py:327
  tests\ru\hse\client\TestServerlessAccountModuleData.py:339
  tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:37
  tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:38
  tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:72
  tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:103
  tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:134
  tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:165
  tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:168
  tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:171
  tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:192
  tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:195
  tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:196
  tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:223
  tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:257
  tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:260
  tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:294
  tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:297
  tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:298
  tests\ru\hse\client\TestServerlessClientIntegrationData.py:43
  tests\ru\hse\client\TestServerlessClientIntegrationData.py:79
  tests\ru\hse\client\TestServerlessClientIntegrationData.py:82
  tests\ru\hse\client\TestServerlessClientIntegrationData.py:127
  tests\ru\hse\client\TestServerlessClientIntegrationData.py:130
  tests\ru\hse\client\TestServerlessClientIntegrationData.py:158
  tests\ru\hse\client\TestServerlessClientIntegrationData.py:190
  tests\ru\hse\client\TestServerlessClientIntegrationData.py:229
  tests\ru\hse\client\TestServerlessClientIntegrationData.py:232
  tests\ru\hse\client\TestServerlessClientIntegrationData.py:278
  tests\ru\hse\client\TestServerlessClientIntegrationData.py:316
  tests\ru\hse\client\TestServerlessClientIntegrationData.py:364
  tests\ru\hse\client\TestServerlessClientIntegrationData.py:394
  tests\ru\hse\client\TestServerlessClientIntegrationData.py:397
  tests\ru\hse\client\TestServerlessClientIntegrationData.py:400
  tests\ru\hse\client\TestServerlessClientIntegrationData.py:432
  tests\ru\hse\client\TestServerlessClientIntegrationData.py:472
  tests\ru\hse\client\TestServerlessClientIntegrationData.py:508
  tests\ru\hse\client\TestServerlessClientIntegrationData.py:511
  tests\ru\hse\client\TestServerlessClientIntegrationData.py:555
  tests\ru\hse\client\TestServerlessClientIntegrationData.py:594
  tests\ru\hse\client\TestServerlessClientIntegrationData.py:597
  tests\ru\hse\client\TestServerlessClientIntegrationData.py:645
B105 hardcoded_password_string: 33
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:20
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:47
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:95
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:130
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:172
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:202
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:242
  tests\ru\hse\client\TestServerlessAccountManagerAuth.py:427
  tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:21
  tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:53
  tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:79
  tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:110
  tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:142
  tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:178
  tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:203
  tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:235
  tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:267
  tests\ru\hse\client\TestServerlessClientIntegrationData.py:20
  tests\ru\hse\client\TestServerlessClientIntegrationData.py:48
  tests\ru\hse\client\TestServerlessClientIntegrationData.py:97
  tests\ru\hse\client\TestServerlessClientIntegrationData.py:137
  tests\ru\hse\client\TestServerlessClientIntegrationData.py:165
  tests\ru\hse\client\TestServerlessClientIntegrationData.py:197
  tests\ru\hse\client\TestServerlessClientIntegrationData.py:239
  tests\ru\hse\client\TestServerlessClientIntegrationData.py:293
  tests\ru\hse\client\TestServerlessClientIntegrationData.py:331
  tests\ru\hse\client\TestServerlessClientIntegrationData.py:371
  tests\ru\hse\client\TestServerlessClientIntegrationData.py:407
  tests\ru\hse\client\TestServerlessClientIntegrationData.py:439
  tests\ru\hse\client\TestServerlessClientIntegrationData.py:479
  tests\ru\hse\client\TestServerlessClientIntegrationData.py:518
  tests\ru\hse\client\TestServerlessClientIntegrationData.py:570
  tests\ru\hse\client\TestServerlessClientIntegrationData.py:612
B404 blacklist: 1
  tests\ru\hse\client\TestServerClientSystem.py:5
B603 subprocess_without_shell_equals_true: 1
  tests\ru\hse\client\TestServerClientSystem.py:34
B607 start_process_with_partial_path: 1
  tests\ru\hse\client\TestServerClientSystem.py:34
```
