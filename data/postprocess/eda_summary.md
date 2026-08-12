# EDA Summary

Train shape: (125973, 43)
Test shape: (22544, 43)

## Missing Values - Test

duration                           0
protocol_type                      0
service                            0
flag                               0
src_bytes                          0
dst_bytes                          0
land                               0
wrong_fragment                     0
urgent                             0
hot                                0
num_failed_logins                  0
logged_in                          0
num_compromised                    0
root_shell                         0
su_attempted                       0
num_root                           0
num_file_creations                 0
num_shells                         0
num_access_files                   0
num_outbound_cmds                  0
is_host_login                      0
is_guest_login                     0
count                              0
srv_count                          0
serror_rate                        0
srv_serror_rate                    0
rerror_rate                        0
srv_rerror_rate                    0
same_srv_rate                      0
diff_srv_rate                      0
srv_diff_host_rate                 0
dst_host_count                     0
dst_host_srv_count                 0
dst_host_same_srv_rate             0
dst_host_diff_srv_rate             0
dst_host_same_src_port_rate        0
dst_host_srv_diff_host_rate        0
dst_host_serror_rate               0
dst_host_srv_serror_rate           0
dst_host_rerror_rate               0
dst_host_srv_rerror_rate           0
label                              0
difficulty_level               22544

## Duplicate Rows
Test: 3
Train: 0

## Label Distribution - Test

label
Attack    12833
Normal     9711

## Label Distribution - Train

label
normal             67343
neptune            41214
satan               3633
ipsweep             3599
portsweep           2931
smurf               2646
nmap                1493
back                 956
teardrop             892
warezclient          890
pod                  201
guess_passwd          53
buffer_overflow       30
warezmaster           20
land                  18
imap                  11
rootkit               10
loadmodule             9
ftp_write              8
multihop               7
phf                    4
perl                   3
spy                    2

## Missing Values - Train

duration                       0
protocol_type                  0
service                        0
flag                           0
src_bytes                      0
dst_bytes                      0
land                           0
wrong_fragment                 0
urgent                         0
hot                            0
num_failed_logins              0
logged_in                      0
num_compromised                0
root_shell                     0
su_attempted                   0
num_root                       0
num_file_creations             0
num_shells                     0
num_access_files               0
num_outbound_cmds              0
is_host_login                  0
is_guest_login                 0
count                          0
srv_count                      0
serror_rate                    0
srv_serror_rate                0
rerror_rate                    0
srv_rerror_rate                0
same_srv_rate                  0
diff_srv_rate                  0
srv_diff_host_rate             0
dst_host_count                 0
dst_host_srv_count             0
dst_host_same_srv_rate         0
dst_host_diff_srv_rate         0
dst_host_same_src_port_rate    0
dst_host_srv_diff_host_rate    0
dst_host_serror_rate           0
dst_host_srv_serror_rate       0
dst_host_rerror_rate           0
dst_host_srv_rerror_rate       0
label                          0
difficulty_level               0

> Note: KDDTest+.txt does not contain difficulty_level. This column is empty in the test CSV and will not be used as a model feature.
